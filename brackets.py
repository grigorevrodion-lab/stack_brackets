from stack import Stack


def check_brackets(sequence: str) -> str:
    stack = Stack()
    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for char in sequence:
        if char in pairs.values():
            stack.push(char)
        elif char in pairs:
            if stack.is_empty():
                return "Несбалансированно"
            if stack.pop() != pairs[char]:
                return "Несбалансированно"

    return "Сбалансированно" if stack.is_empty() else "Несбалансированно"
