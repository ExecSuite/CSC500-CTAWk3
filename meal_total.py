# Part 1 — Restaurant Bill Calculator
# Tip: 18%, Sales Tax: 7%
# Usage: python meal_total.py

from decimal import Decimal, ROUND_HALF_UP, InvalidOperation

TIP_RATE = Decimal("0.18")
TAX_RATE = Decimal("0.07")

def money(x: Decimal) -> str:
    return f"${x.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}"

def read_amount(prompt: str) -> Decimal:
    while True:
        raw = input(prompt).strip()
        try:
            amt = Decimal(raw)
            if amt < 0:
                print("Please enter a non-negative amount.")
                continue
            return amt
        except (InvalidOperation, ValueError):
            print("Please enter a valid number, e.g., 23.50")

def main():
    print("=== Meal Total Calculator ===")
    food = read_amount("Enter the charge for the food: $")
    tip = food * TIP_RATE
    tax = food * TAX_RATE
    total = food + tip + tax

    print("\nItemized Receipt:")
    print(f"  Food: {money(food)}")
    print(f"  Tip (18%): {money(tip)}")
    print(f"  Sales Tax (7%): {money(tax)}")
    print("-" * 28)
    print(f"  Total: {money(total)}")

if __name__ == "__main__":
    main()
