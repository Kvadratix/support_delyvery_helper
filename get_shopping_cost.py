def get_shopping_cost(quantity, is_express=False, has_promo=False):
    if quantity <= 0:
        return 0

    total = 1000
    for i in range(2, quantity + 1):
        total += 120

    if is_express:
        total += 500

    if has_promo:
        total = round(total * 0.85)

    return total

def create_support_reply(quantity, is_express, has_promo, cost):
    tariff_name = "экспресс-доставки" if is_express else "стандартной доставки"
    promo_note = " с учётом скидки 15% по промокоду" if has_promo else ""

    reply = (
        f"\n--- Готовый ответ для клиента ---\n"
        f"Здравствуйте! Рассчитали стоимость {tariff_name} для вашего заказа ({quantity} шт.){promo_note}.\n"
        f"Базовый тариф: 1 000 ₽ за первый товар и 120 ₽ за каждый следующий.\n"
        f"Итоговая сумма доставки составит {cost} ₽. Оформляем заказ?\n"
        f"---------------------------------"
    )
    return reply

# Функция-валидатор для вопросов "да/нет"
def ask_yes_no(question):
    while True:
        answer = input(question).strip().lower()
        if answer == "да":
            return True
        elif answer == "нет":
            return False
        else:
            print("Ошибка ввода. Пожалуйста, введите только «да» или «нет».")

# Функция-валидатор для количества товаров
def ask_quantity(question):
    while True:
        raw_value = input(question).strip()
        if raw_value.isdigit() and int(raw_value) > 0:
            return int(raw_value)
        else:
            print("Ошибка ввода. Введите целое положительное число (например, 1 или 5).")

print("=== Помощник специалиста поддержки: расчёт доставки ===")
n = ask_quantity("Введите количество товаров в заказе: ")
is_express = ask_yes_no("Нужна экспресс-доставка? (да/нет): ")
has_promo = ask_yes_no("Применить промокод на скидку 15%? (да/нет): ")

shipping_cost = get_shopping_cost(n, is_express, has_promo)
print(create_support_reply(n, is_express, has_promo, shipping_cost))