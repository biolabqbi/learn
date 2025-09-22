def sum_two(a, b):
    """Возвращает сумму двух чисел с проверкой типов."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("a и b должны быть числами")
    return a + b


if __name__ == "__main__":
    try:
        x = float(input("Введите первое число: "))
        y = float(input("Введите второе число: "))
        print("Сумма:", sum_two(x, y))
    except Exception as e:
        print("Ошибка:", e)
