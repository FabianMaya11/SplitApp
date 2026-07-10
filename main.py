from decimal import InvalidOperation

from expense_splitter import split_expenses, to_money


def ask_positive_int(message):
    while True:
        user_input = input(message).strip()

        try:
            number = int(user_input)
            if number > 0:
                return number
            print("Ingresa un numero mayor que cero.")
        except ValueError:
            print("Ingresa un numero entero valido.")


def ask_name(position):
    while True:
        name = input(f"Nombre de la persona {position}: ").strip()

        if name:
            return name

        print("El nombre no puede estar vacio.")


def ask_amount(name):
    while True:
        user_input = input(f"Cuanto pago {name}? $").strip()

        try:
            amount = to_money(user_input)
            if amount >= 0:
                return amount
            print("El monto no puede ser negativo.")
        except InvalidOperation:
            print("Ingresa un monto valido, por ejemplo: 125.50")


def collect_members():
    number_of_members = ask_positive_int("Cuantas personas hay en el grupo? ")
    members = []

    for position in range(1, number_of_members + 1):
        name = ask_name(position)
        paid = ask_amount(name)
        members.append({"name": name, "paid": paid})

    return members


def show_summary(result):
    print("\nResumen")
    print("-" * 40)
    print(f"Total gastado: ${result['total']}")
    print(f"Aporte equitativo por persona: ${result['equal_share']}")

    print("\nBalance por persona:")
    for person in result["balances"]:
        balance = person["balance"]

        if balance > 0:
            status = f"pago de mas ${balance}"
        elif balance < 0:
            status = f"pago de menos ${abs(balance)}"
        else:
            status = "esta en equilibrio"

        print(f"- {person['name']}: pago ${person['paid']} y {status}")

    print("\nPagos sugeridos:")
    if not result["payments"]:
        print("No se necesitan pagos. Todos aportaron lo mismo.")
        return

    for payment in result["payments"]:
        print(
            f"- {payment['from']} debe pagarle ${payment['amount']} "
            f"a {payment['to']}"
        )


def main():
    print("Divisor de gastos grupales")
    print("=" * 40)

    members = collect_members()
    result = split_expenses(members)
    show_summary(result)


if __name__ == "__main__":
    main()
