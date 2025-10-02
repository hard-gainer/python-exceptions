# Расширьте предыдущую программу, чтобы она также обрабатывала ситуацию, когда пользователь вводит строку вместо числа.
# Используйте несколько блоков except для обработки разных типов исключений.

if __name__ == "__main__":
    a = input("Input a:")
    b = input("Input b:")
    try:
        print(int(a)/int(b))
    except ZeroDivisionError:
        print(f"error: division by zero")
    except ValueError:
        print(f"error: a and b must be a number")