def read_int(prompt: str, min_value=None, max_value=None) -> int:
    while True:
        try:
            v = int(input(prompt).strip())
            if min_value is not None and v < min_value:
                print(f"Enter a number >= {min_value}."); continue
            if max_value is not None and v > max_value:
                print(f"Enter a number <= {max_value}."); continue
            return v
        except ValueError:
            print("Invalid number, try again.")

def read_float(prompt: str, min_value=None, max_value=None) -> float:
    while True:
        try:
            v = float(input(prompt).strip())
            if min_value is not None and v < min_value:
                print(f"Enter a number >= {min_value}."); continue
            if max_value is not None and v > max_value:
                print(f"Enter a number <= {max_value}."); continue
            return v
        except ValueError:
            print("Invalid number, try again.")

def read_nonempty(prompt: str) -> str:
    while True:
        s = input(prompt).strip()
        if s: return s
        print("Value cannot be empty.")