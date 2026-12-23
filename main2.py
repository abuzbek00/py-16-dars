mashinalar = {
    "bmw": "Germany",
    "mercedes": "Germany",
    "toyota": "Japan",
    "chevrolet": "USA",
    "kia": "South Korea",
    "hyundai": "South Korea",
}

model = input("Modelni kiriting: ").lower()

if model in mashinalar:
    print(f"{model.upper()} {mashinalar[model]}da ishlab chiqarilgan")
else:
    print("Bunday mashina modeli mavjud emas")