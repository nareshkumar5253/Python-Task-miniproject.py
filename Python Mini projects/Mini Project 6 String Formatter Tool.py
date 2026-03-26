# Input
name = input("Enter your name: ")
product = input("Enter product: ")

# Format sentence
print(f"\n{name} purchased {product} successfully!")

#  Alignment
print("\n--- Format Output ---")

print(f"Left   : {name:<10}")
print(f"Right  : {name:>10}")
print(f"Center : {name:^10}")