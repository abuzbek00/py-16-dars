reyting = {
    "Ali": 85,
    "Hasan": 76,
    "Aziz": 92,
    "Malika": 54,
    "Jasur": 48,
}

for ism in list(reyting.keys()):
    if reyting[ism] < 60:
        del reyting[ism]

print("60 balldan yuqori ball olgan talabalar:")
for ism, ball in reyting.items():
    if ball > 60:
        print(f"Talaba: {ism}, Ball: {ball}")