# Part 2 — 24-hour Alarm Clock
# Usage: python alarm_clock.py

def read_int(prompt: str, min_val=None, max_val=None):
    while True:
        raw = input(prompt).strip()
        try:
            val = int(raw)
            if min_val is not None and val < min_val:
                print(f"Please enter a number >= {min_val}.")
                continue
            if max_val is not None and val > max_val:
                print(f"Please enter a number <= {max_val}.")
                continue
            return val
        except ValueError:
            print("Please enter a whole number (integer).")

def to_ampm(hour24: int) -> str:
    hour = hour24 % 24
    suffix = "AM" if 0 <= hour < 12 else "PM"
    h12 = 12 if hour % 12 == 0 else hour % 12
    return f"{h12}:00 {suffix}"

def main():
    print("=== Alarm Time Calculator (24-hour clock) ===")
    current = read_int("What is the current time (0-23)? ", 0, 23)
    wait = read_int("How many hours until the alarm? (>=0): ", 0)
    alarm_hour = (current + wait) % 24
    print(f"\nThe alarm will go off at {alarm_hour:02d}:00 (24-hour).")
    print(f"That's {to_ampm(alarm_hour)} in 12-hour format.")

if __name__ == "__main__":
    main()
