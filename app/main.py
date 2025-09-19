from app.utils.check_data import check_total_cost

def main():
    try:
        qty = int(input("Введите количество скрепок: "))
        total = check_total_cost(qty)
        print(f"Общая стоимость заказа: {total} руб.")
    except ValueError as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()