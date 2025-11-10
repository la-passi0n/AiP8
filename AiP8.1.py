countries = {
    "Россия": "Москва",
    "Германия": "Берлин",
    "Франция": "Париж",
    "Италия": "Рим",
    "Испания": "Мадрид",
    "Великобритания": "Лондон",
    "США": "Вашингтон",
    "Китай": "Пекин",
    "Япония": "Токио",
    "Канада": "Оттава"
}

print("a) Все пары ключ-значение:")

for country, capital in countries.items():
    print(f"{country}: {capital}")


print("b) Столица для определенной страны:")
target_country = "Франция"
if target_country in countries:
    print(f"Столица {target_country}: {countries[target_country]}")
else:
    print(f"Страна {target_country} не найдена в словаре")


print("c) Словарь отсортированный по названиям стран:")

sorted_countries = dict(sorted(countries.items()))

for country, capital in sorted_countries.items():
    print(f"{country}: {capital}")