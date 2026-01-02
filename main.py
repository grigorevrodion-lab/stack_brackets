from brackets import check_brackets

if __name__ == "__main__":
    sequence = input("Введите строку со скобками: ")
    result = check_brackets(sequence)
    print(result)
