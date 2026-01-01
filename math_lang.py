# MathLang: A tiny word-based math language

# Dictionary to convert number words to integers
WORD_TO_NUMBER = {
    "zero": 0,
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10
}

def parse_number(token):
    """
    Converts a word or digit into an integer.
    """
    token = token.lower()
    if token.isdigit():
        return int(token)
    if token in WORD_TO_NUMBER:
        return WORD_TO_NUMBER[token]
    raise ValueError(f"Unknown number: {token}")

def run_wordcalc(command):
    """
    Parses and executes a WordCalc command.
    """

    # Normalize input
    tokens = command.lower().strip().split()
   

    if len(tokens) < 4:
        raise ValueError("Incomplete command")

    if tokens[0] == "add" and "and" in tokens:
        num1 = parse_number(tokens[1])
        num2 = parse_number(tokens[tokens.index("and") + 1])
        return num1 + num2

    elif tokens[0] == "subtract" and "from" in tokens:
        num1 = parse_number(tokens[1])
        num2 = parse_number(tokens[tokens.index("from") + 1])
        return num2 - num1

    elif tokens[0] == "multiply" and "and" in tokens:
        num1 = parse_number(tokens[1])
        num2 = parse_number(tokens[tokens.index("and") + 1])
        return num1 * num2

    elif tokens[0] == "divide" and "by" in tokens:
        num1 = parse_number(tokens[1])
        num2 = parse_number(tokens[tokens.index("by") + 1])
        if num2 == 0:
            raise ValueError("Division by zero is not allowed")
        return num1 / num2

    else:
        raise ValueError("Invalid MathLang command")

# Example usage
if __name__ == "__main__":
    while True:
        user_input = input("WordCalc> ")
        if user_input.lower() in ["quit", "exit"]:
            break
        try:
            result = run_wordcalc(user_input)
            print("Result:", result)
        except Exception as e:
            print("Error:", e)
