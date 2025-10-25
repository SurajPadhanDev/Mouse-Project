qimport random

while True:
    a = input("enter his name (or type 'exit' to quit): ")
    if a.lower() == 'exit':
        break
    
    b = input("enter her name (or type 'exit' to quit): ")
    if b.lower() == 'exit':
        break
    
    d = random.randint(1, 100)
    print(f"The random number for {a} and {b} is: {d}")
    print("-" * 30) # Separator for clarity
