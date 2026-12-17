import math

a = float(input("Введіть сторону a: "))
b = float(input("Введіть сторону b: "))
c = float(input("Введіть сторону c: "))

if a <= 0 or b <= 0 or c <= 0:
    print("Помилка: сторони мають бути додатними.")

elif a + b <= c or a + c <= b or b + c <= a:
    print("Помилка: такі сторони не утворюють трикутник.")

else:
    p = (a + b + c) / 2
    expression = p * (p - a) * (p - b) * (p - c)

    if expression < 0 and abs(expression) < 1e-12:
        expression = 0

    if expression < 0:
        print("Помилка: підкореневий вираз від'ємний.")
    else:
        area = math.sqrt(expression)
        print(f"Площа трикутника: {area:.2f}")