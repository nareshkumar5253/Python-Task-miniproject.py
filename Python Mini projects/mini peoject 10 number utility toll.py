def convert(n):
    print("Binary:", bin(n))
    print("Octal :", oct(n))
    print("Hex   :", hex(n))


def format_num(n):
    print("With commas:", f"{n:,}")
    print("Scientific :", f"{n:.2e}")


num = int(input("Enter number: "))

convert(num)
format_num(num)