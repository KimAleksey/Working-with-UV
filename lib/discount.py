def my_decorator_of_decorator(num):
    def my_decorator(func):
        def wrapper(*args, **kwargs):
            print("Starting discount calculation...")
            result = func(*args, **kwargs)
            for _ in range(num):
                print("Calculating discount...")
            print(f"Finished discount calculation.\nDiscount: {result}")
            return result
        return wrapper
    return my_decorator


def check_int_float(value):
    if not (isinstance(value, int) or isinstance(value, float)):
        raise TypeError("Значение должно быть типом int или float")


@my_decorator_of_decorator(5)
def discount_calc(amount: int|float, discount: int|float) -> float:
    check_int_float(amount)
    check_int_float(discount)
    if amount < 0 or discount < 0:
        raise ValueError("Число не может быть отрицательным")
    try:
        return round(amount / discount, 2)
    except ZeroDivisionError:
        print("Скидка не применяется")
        return 0