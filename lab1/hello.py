name = input("Введите имя: ")
birth_date = input("Введите дату рождения: ")

birth_year = int(birth_date[-4:])
age = 2026 - birth_year

print("Привет,", name)
print("Возраст на конец года:", age)