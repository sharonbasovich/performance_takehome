"""Reproduce the fictional one-month comparison in the adjacent practice case."""

from datetime import date
from decimal import Decimal


def main() -> None:
    delivery_start = date(2031, 2, 1)
    delivery_end = date(2031, 3, 1)
    accelerator_count = 2
    reserved_hours = (delivery_end - delivery_start).days * 24 * accelerator_count

    matching_ask = Decimal("5376")
    proposed_fee = Decimal("3.98") * reserved_hours
    discount_factor = Decimal("1.01")
    ask_pv = matching_ask / discount_factor
    prepaid_saving = ask_pv - proposed_fee
    arrears_saving = ask_pv - proposed_fee / discount_factor

    print(f"Reserved accelerator-hours: {reserved_hours}")
    print(f"Matching ask per accelerator-hour: ${matching_ask / reserved_hours:.2f}")
    print(f"Present value of matching ask: ${ask_pv:.2f}")
    print(f"Buyer saving with upfront payment: {prepaid_saving:+.2f} USD")
    print(f"Buyer saving with payment in arrears: {arrears_saving:+.2f} USD")


if __name__ == "__main__":
    main()
