def check_total_cost(input_data: int) -> float:
    if input_data <= 0:
        raise ValueError("Количество должно быть положительным числом")

    if 1 <= input_data <= 100:
        price = 10
    elif 101 <= input_data <= 200:
        price = 9
    elif 201 <= input_data <= 300:
        price = 8
    else:
        price = 7

    return input_data * price