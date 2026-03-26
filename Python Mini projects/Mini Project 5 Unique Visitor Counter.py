visitors = set()

while True:
    name = input("Enter visitor name (or 'exit'): ")

    if name == "exit":
        break

    visitors.add(name)  

print("\nUnique Visitors:")
for v in visitors:
    print(v)

print("Total Unique Visitors:", len(visitors))