from decimal import Decimal, ROUND_HALF_UP


CENT = Decimal("0.01")


def to_money(value):
    """Convierte un numero a dinero con dos decimales."""
    return Decimal(str(value)).quantize(CENT, rounding=ROUND_HALF_UP)


def calculate_total(members):
    """Suma todo lo que pago el grupo."""
    total = Decimal("0.00")

    for member in members:
        total += member["paid"]

    return to_money(total)


def calculate_equal_share(total, number_of_members):
    """Calcula cuanto le corresponde pagar a cada integrante."""
    return to_money(total / number_of_members)


def calculate_balances(members, equal_share):
    """Calcula si cada persona pago de mas, de menos o justo lo necesario."""
    balances = []

    for member in members:
        balance = to_money(member["paid"] - equal_share)
        balances.append(
            {
                "name": member["name"],
                "paid": member["paid"],
                "balance": balance,
            }
        )

    return balances


def simplify_payments(balances):
    """Genera una lista corta de pagos entre deudores y acreedores."""
    debtors = []
    creditors = []

    for person in balances:
        if person["balance"] < 0:
            debtors.append({"name": person["name"], "amount": abs(person["balance"])})
        elif person["balance"] > 0:
            creditors.append({"name": person["name"], "amount": person["balance"]})

    payments = []
    debtor_index = 0
    creditor_index = 0

    # Empareja deudores con acreedores hasta cubrir los balances pendientes.
    while debtor_index < len(debtors) and creditor_index < len(creditors):
        debtor = debtors[debtor_index]
        creditor = creditors[creditor_index]
        amount = min(debtor["amount"], creditor["amount"])

        payments.append(
            {
                "from": debtor["name"],
                "to": creditor["name"],
                "amount": to_money(amount),
            }
        )

        debtor["amount"] = to_money(debtor["amount"] - amount)
        creditor["amount"] = to_money(creditor["amount"] - amount)

        if debtor["amount"] == 0:
            debtor_index += 1

        if creditor["amount"] == 0:
            creditor_index += 1

    return payments


def split_expenses(members):
    """Ejecuta el calculo completo y devuelve un resumen reutilizable."""
    total = calculate_total(members)
    equal_share = calculate_equal_share(total, len(members))
    balances = calculate_balances(members, equal_share)
    payments = simplify_payments(balances)

    return {
        "total": total,
        "equal_share": equal_share,
        "balances": balances,
        "payments": payments,
    }
