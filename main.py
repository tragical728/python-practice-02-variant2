print("=== КОНВЕРТЕР ЕДИНИЦ ===")

# номер: (название, коэффициент/функция, единица до, единица после)
CONVERTERS = {
    1: ("Цельсий -> Фаренгейт", lambda v: v * 9 / 5 + 32, "C", "F"),
    2: ("Километры -> Мили", lambda v: v * 0.621371, "км", "миль"),
    3: ("Килограммы -> Фунты", lambda v: v * 2.20462, "кг", "фунтов"),
    4: ("Метры -> Футы", lambda v: v * 3.28084, "м", "футов"),
    # новые преобразования (практическая работа №2)
    5: ("Литры -> Галлоны", lambda v: v * 0.264172, "л", "галлонов"),
    6: ("Мегабайты -> Гигабайты", lambda v: v / 1024, "МБ", "ГБ"),
    7: ("Фаренгейт -> Цельсий", lambda v: (v - 32) * 5 / 9, "F", "C"),
    8: ("Сантиметры -> Дюймы", lambda v: v / 2.54, "см", "дюймов"),
}


def show_menu():
    print("\nВыберите конвертер:\n")
    for number, (title, _, _, _) in CONVERTERS.items():
        print(f"{number}. {title}")


def read_choice():
    """Запрашивает номер преобразования, пока он не будет корректным."""
    while True:
        try:
            choice = int(input("\nВаш выбор: "))
        except ValueError:
            print("Ошибка: введите номер преобразования цифрой.")
            continue
        if choice in CONVERTERS:
            return choice
        print("Ошибка: неизвестный номер преобразования.")


def read_value():
    """Запрашивает число, пока пользователь не введёт корректное значение."""
    while True:
        try:
            return float(input("\nВведите значение: ").replace(",", "."))
        except ValueError:
            print("Ошибка: необходимо ввести число.")


def ask_continue(prompt):
    """Спрашивает да/нет, пока пользователь не даст корректный ответ."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ["да", "д"]:
            return True
        if answer in ["нет", "н"]:
            return False
        print("Ошибка: введите «да» или «нет».")


def format_number(value):
    if value.is_integer():
        return str(int(value))
    return str(value)


while True:
    show_menu()
    choice = read_choice()
    value = read_value()

    _, convert, unit_from, unit_to = CONVERTERS[choice]
    result = convert(value)
    print(f"\n{format_number(value)} {unit_from} = {result:.2f} {unit_to}\n")

    if not ask_continue("Выполнить ещё одно преобразование? (да/нет): "):
        break

print("\nРабота программы завершена.")
