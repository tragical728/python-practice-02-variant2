import math

from cli_support import ArgumentParser, finite_float, number_argument, precision_value, report_error, run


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


CLI_CONVERSIONS = {
    "celsius-fahrenheit": (1, "Celsius -> Fahrenheit"),
    "km-miles": (2, "Kilometers -> Miles"),
    "kg-pounds": (3, "Kilograms -> Pounds"),
    "m-feet": (4, "Meters -> Feet"),
    "liters-gallons": (5, "Liters -> Gallons"),
    "mb-gb": (6, "Megabytes -> Gigabytes"),
    "fahrenheit-celsius": (7, "Fahrenheit -> Celsius"),
    "cm-inches": (8, "Centimeters -> Inches"),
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
            report_error(ValueError("Введите номер преобразования цифрой."), "Выбор конвертера")
            continue
        if choice in CONVERTERS:
            return choice
        report_error(ValueError("Неизвестный номер преобразования."), "Выбор конвертера")


def read_value():
    """Запрашивает число, пока пользователь не введёт корректное значение."""
    while True:
        try:
            return finite_float(input("\nВведите значение: "))
        except ValueError as error:
            report_error(error, "Ввод значения для преобразования")


def ask_continue(prompt):
    """Спрашивает да/нет, пока пользователь не даст корректный ответ."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ["да", "д"]:
            return True
        if answer in ["нет", "н"]:
            return False
        report_error(ValueError("Введите «да» или «нет»."), "Ответ на вопрос о продолжении")


def format_number(value):
    if value.is_integer():
        return str(int(value))
    return str(value)


def convert_value(choice, value):
    _, convert, _, _ = CONVERTERS[choice]
    result = convert(value)
    if not math.isfinite(result):
        raise OverflowError("Результат преобразования слишком большой.")
    return result


def interactive():
    print("=== КОНВЕРТЕР ЕДИНИЦ ===")
    while True:
        show_menu()
        choice = read_choice()
        value = read_value()

        title, _, unit_from, unit_to = CONVERTERS[choice]
        try:
            result = convert_value(choice, value)
        except OverflowError as error:
            report_error(error, title)
        else:
            print(f"\n{format_number(value)} {unit_from} = {result:.2f} {unit_to}\n")

        if not ask_continue("Выполнить ещё одно преобразование? (да/нет): "):
            break

    print("\nРабота программы завершена.")


def command_line():
    parser = ArgumentParser(description="Конвертер единиц", allow_abbrev=False)
    parser.add_argument("value", nargs="?", type=number_argument, help="исходное значение")
    parser.add_argument("--conversion", choices=CLI_CONVERSIONS, help="вид преобразования")
    parser.add_argument("--precision", type=precision_value, help="число знаков после запятой")
    parser.add_argument("--list", action="store_true", help="показать список преобразований")
    operation_context = "Разбор аргументов конвертера"

    try:
        args = parser.parse_args()
        if args.list:
            for name, (_, title) in CLI_CONVERSIONS.items():
                print(f"{name}: {title}")
            return
        if args.value is None or args.conversion is None:
            parser.error("Укажите значение и параметр --conversion или используйте --list.")
        choice, title = CLI_CONVERSIONS[args.conversion]
        operation_context = f"Преобразование {args.conversion}"
        result = convert_value(choice, args.value)
    except (ValueError, OverflowError) as error:
        report_error(error, operation_context)
        return 1

    formatted = str(result) if args.precision is None else f"{result:.{args.precision}f}"
    print(f"Input value: {format_number(args.value)}")
    print(f"Conversion: {title}")
    print(f"Result: {formatted}")


if __name__ == "__main__":
    raise SystemExit(run(interactive, command_line))
