def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    if imc < 18.5:
        status = "Abaixo do peso"
    elif imc < 25:
        status = "Peso normal"
    elif imc < 30:
        status = "Sobrepeso"
    else:
        status = "Obesidade"
    return round(imc, 2), status

def converter_temperatura(celsius):
    return (celsius * 9/5) + 32

if _name_ == "_main_":
    peso = float(input("Peso (kg): "))
    altura = float(input("Altura (m): "))
    imc, status = calcular_imc(peso, altura)
    print(f"Seu IMC é {imc} - {status}")

    c = float(input("\nTemperatura em Celsius: "))
    print(f"{c}°C = {converter_temperatura(c)}°F")
