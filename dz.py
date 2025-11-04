from datetime import datetime

# 1. Запрашиваем дату рождения
def get_birth_date():
    while True:
        try:
            day = int(input("Введите день рождения (1–31): "))
            month = int(input("Введите месяц рождения (1–12): "))
            year = int(input("Введите год рождения: "))
            
            # Проверяем корректность даты
            birth_date = datetime(year, month, day)
            return birth_date
        except ValueError:
            print("Ошибка: введена некорректная дата. Попробуйте снова.")

# 2. Определяем день недели
def get_weekday(date_obj):
    weekdays = ['понедельник', 'вторник', 'среда', 'четверг',
                'пятница', 'суббота', 'воскресенье']
    return weekdays[date_obj.weekday()]

# 3. Проверяем, високосный ли год
def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

# 4. Считаем возраст
def calculate_age(birth_date):
    today = datetime.now()
    age = today.year - birth_date.year
    
    # Корректируем, если день рождения ещё не наступил в этом году
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1
    return age

# 5. Рисуем дату звёздочками (как на электронном табло)
def print_date_as_stars(date_obj):
    # Шаблоны цифр 0–9 (высота 5 строк, ширина 3 символа)
    digits = {
        '0': [" *** ", "*   *", "*   *", "*   *", " *** "],
        '1': ["  *  ", " **  ", "  *  ", "  *  ", " *** "],
        '2': [" *** ", "    *", " *** ", "*    ", " *** "],
        '3': [" *** ", "    *", " *** ", "    *", " *** "],
        '4': ["*   *", "*   *", " *** ", "    *", "    *"],
        '5': [" *** ", "*    ", " *** ", "    *", " *** "],
        '6': [" *** ", "*    ", " *** ", "*   *", " *** "],
        '7': [" *** ", "    *", "    *", "    *", "    *"],
        '8': [" *** ", "*   *", " *** ", "*   *", " *** "],
        '9': [" *** ", "*   *", " *** ", "    *", " *** "]
    }
    
    # Формируем строку даты в формате ДД ММ ГГГГ
    date_str = date_obj.strftime("%d %m %Y")  # например, "30 10 2025"
    
    # Разбиваем на символы (убираем пробелы для отрисовки, но сохраняем позиции)
    chars = list(date_str)
    
    # Собираем 5 строк вывода
    lines = ["", "", "", "", ""]
    
    for char in chars:
        if char == ' ':
            # Добавляем пробел между частями даты
            for i in range(5):
                lines[i] += "   "  # 3 пробела
        else:
            # Берём шаблон цифры
            digit_lines = digits[char]
            for i in range(5):
                lines[i] += digit_lines[i] + " "  # добавляем цифру и пробел после
    
    # Выводим результат
    print("\nВаша дата рождения в формате электронного табло:")
    for line in lines:
        print(line)

# Основная программа
def main():
    print("=== Определение информации о дате рождения ===\n")
    
    # Получаем дату рождения
    birth_date = get_birth_date()
    
    # Вычисляем данные
    weekday = get_weekday(birth_date)
    leap_year = is_leap_year(birth_date.year)
    age = calculate_age(birth_date)
    
    # Выводим результаты
    print(f"\nРезультаты:")
    print(f"Дата рождения: {birth_date.strftime('%d.%m.%Y')}")
    print(f"День недели: {weekday}")
    print(f"Високосный год: {'Да' if leap_year else 'Нет'}")
    print(f"Ваш возраст: {age} лет")
    
    # Рисуем дату звёздочками
    print_date_as_stars(birth_date)

# Запускаем программу
if __name__ == "__main__":
    main()

    input("\nНажмите Enter, чтобы закрыть программу...")