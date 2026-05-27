def calcular_imc(peso, altura):
    return peso / (altura ** 2)


def classificar(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25.0:
        return "Peso normal"
    elif imc < 30.0:
        return "Soberpeso"
    else:
        return "Obisidade"


if __name__ == "__main__":
    peso = float(input("Peso (kg): "))
    altura = float(input("Altura (m): "))
    imc = calcular_imc(peso, altura)
    print(f"IMC: {imc:.1f} — {classificar(imc)}")
