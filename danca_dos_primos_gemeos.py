PI = 3.141592653589793
E = 2.718281828459045

def calcular_potencia_inteira(base, expoente):
    resultado = 1.0
    contador = 0
    while contador < expoente:
        resultado = resultado * base
        contador = contador + 1
    return resultado

def calcular_ln(valor):
    reducoes = 0
    temp = valor
    while temp > 2.0:
        temp = temp / E
        reducoes = reducoes + 1
    while temp < 0.5:
        temp = temp * E
        reducoes = reducoes - 1

    y = (temp - 1.0) / (temp + 1.0)
    y2 = y * y
    termo = y
    soma = 0.0
    denominador = 1.0
    contador = 0
    while contador < 55:
        soma = soma + (termo / denominador)
        termo = termo * y2
        denominador = denominador + 2.0
        contador = contador + 1

    return (2.0 * soma) + reducoes

def calcular_exp(expoente):
    parte_inteira = int(expoente)
    if expoente < 0.0 and expoente != float(parte_inteira):
        parte_inteira = parte_inteira - 1
    parte_fracionaria = expoente - parte_inteira

    res_inteiro = 1.0
    if parte_inteira >= 0:
        res_inteiro = calcular_potencia_inteira(E, parte_inteira)
    else:
        res_inteiro = 1.0 / calcular_potencia_inteira(E, -parte_inteira)

    termo = 1.0
    soma = 1.0
    contador = 1
    while contador < 45:
        termo = termo * parte_fracionaria / contador
        soma = soma + termo
        contador = contador + 1

    return res_inteiro * soma

def calcular_ln_fatorial(numero):
    soma = 0.0
    contador = 1
    while contador <= numero:
        soma = soma + calcular_ln(float(contador))
        contador = contador + 1
    return soma

def obter_k(n):
    resto = n % 3
    if resto == 1:
        return 3
    else:
        if resto == 2:
            return 6
        else:
            return 12

def avaliar_equacao_e_derivada(x, n, valor_P, ln_A, ln_num_B, ln_constante, ln_pi):
    # Calcula ln(B(x)) = ln((4k-1)! * 3) - x * ln(pi)
    ln_B = ln_num_B - (x * ln_pi)

    # Metodo Log-Sum-Exp para ln(A + B(x))
    if ln_A > ln_B:
        maior = ln_A
        diferenca = ln_B - ln_A
    else:
        maior = ln_B
        diferenca = ln_A - ln_B

    if diferenca < -700.0:
        ln_soma = maior
        peso_B = 0.0
    else:
        exp_dif = calcular_exp(diferenca)
        ln_soma = maior + calcular_ln(1.0 + exp_dif)
        # Fracao B / (A + B) para a derivada exata
        if ln_A > ln_B:
            peso_B = exp_dif / (1.0 + exp_dif)
        else:
            peso_B = 1.0 / (1.0 + exp_dif)

    # Equacao f(x) = x - 3*P*ln(x) + ln(327/6) + 0.5*ln(A + B(x)) = 0
    fx = x - (3.0 * valor_P * calcular_ln(x)) + ln_constante + (0.5 * ln_soma)

    # Derivada f'(x) = 1 - (3*P)/x - 0.5 * ln(pi) * (B / (A + B))
    dfx = 1.0 - ((3.0 * valor_P) / x) - (0.5 * ln_pi * peso_B)

    return fx, dfx

def encontrar_primo_por_ordem(n, valor_P, chute_inicial):
    k = obter_k(n)
    ln_A = calcular_ln_fatorial(n)
    ln_num_B = calcular_ln_fatorial(4 * k - 1) + calcular_ln(3.0)
    ln_constante = calcular_ln(327.0 / 6.0)
    ln_pi = calcular_ln(PI)

    x_atual = float(chute_inicial)
    iteracao = 0
    while iteracao < 100:
        fx, dfx = avaliar_equacao_e_derivada(x_atual, n, valor_P, ln_A, ln_num_B, ln_constante, ln_pi)
        if dfx == 0.0:
            break
        passo = fx / dfx
        x_atual = x_atual - passo
        if x_atual < 2.0:
            x_atual = 2.0001
        if passo < 0.0:
            modulo_passo = -passo
        else:
            modulo_passo = passo
        if modulo_passo < 0.00000001:
            break
        iteracao = iteracao + 1

    return x_atual

def recuperar_primo_da_frequencia(n, frequencia_hz, f0, chute_inicial):
    # Como f = f0 * P(x, n), basta dividir f por f0 para obter P
    valor_P = frequencia_hz / f0
    return encontrar_primo_por_ordem(n, valor_P, chute_inicial)

# --- TESTES DE INVERSAO ---
print("Ordem (n) | Entrada P (ou f/f0) | Primo Recuperado (x)")
print("-------------------------------------------------------")

# Caso 1: n = 1, P = 4.424242... (chute inicial pequeno = 3.0 para pegar a raiz menor)
p_n1 = encontrar_primo_por_ordem(1, 4.4242422937, 3.0)
print("1         | 4.4242              |", round(p_n1, 4))

# Caso 2: n = 3, P = 10.794589... (chute inicial = 10.0)
p_n3 = encontrar_primo_por_ordem(3, 10.7945897268, 10.0)
print("3         | 10.7946             |", round(p_n3, 4))

# Caso 3: n = 10, P = 8.456756... (a partir de n >= 6 a raiz e unica, chute >= 40)
p_n10 = encontrar_primo_por_ordem(10, 8.4567564561, 100.0)
print("10        | 8.4568              |", round(p_n10, 4))

# Caso 4: n = 50, P = 71.427816...
p_n50 = encontrar_primo_por_ordem(50, 71.4278165826, 1500.0)
print("50        | 71.4278             |", round(p_n50, 4))

# Caso 5: n = 100, recuperando diretamente da frequencia f = 8906.0215 Hz (com f0 = 55 Hz)
p_n100 = recuperar_primo_da_frequencia(100, 8906.0215, 55.0, 3800.0)
print("100       | f = 8906.02 Hz      |", round(p_n100, 4))
