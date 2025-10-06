operacao = input("Digite a operação: ")

partes = operacao.split()

i = 1
resultado = float(partes[0])

while i < len(partes):
    operador = partes[i]
    proxNumero = float(partes[i + 1])
        
    if operador == "+":
        resultado = resultado + proxNumero
    elif operador == "-":
        resultado = resultado - proxNumero
    elif operador == "x" or operador == "*":
        resultado = resultado * proxNumero
    elif operador == "/" or operador == ":":
        resultado = resultado / proxNumero
    else:
        print("Operador inválido.")
        exit()
    i += 2

if resultado == int(resultado):
    print(f"O resultado é: {int(resultado)}")
else:
    print(f"O resultado é: {resultado:.2f}")
