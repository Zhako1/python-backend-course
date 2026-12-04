items = []
total = 0

while True:
    line = input("Введите товар, цену и количество: ")

    if line == "":
        break

    parts = line.split()

    if len(parts) != 3:
        print("Введите три значения!")
        continue

    name = parts[0]

    try:
        price = float(parts[1])
        count = int(parts[2])
    except ValueError:
        print("Цена и количество должны быть числами!")
        continue

    if count <= 0 or price < 0:
        print("Неверная цена или количество!")
        continue

    summa = price * count
    total += summa

    items.append(f"{name} {count} x {price:.2f} = {summa:.2f}")

discount = 0

if total >= 30000:
    discount = total * 0.1
elif total >= 10000:
    discount = total * 0.05

print("\nЧек:")

for item in items:
    print(item)

print("--------------------------------")
print(f"Итого: {total:.2f}")
print(f"Скидка: {discount:.2f}")
print(f"К оплате: {total - discount:.2f}")