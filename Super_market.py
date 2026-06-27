import random
gi = {
    "Milk": 3.00,
    "Bread": 4.25,
    "Eggs": 4.99,
    "Butter": 4.75
}
si = random.sample(list(gi.items()), 4)
print("Shopping List")
print("-" * 30)
t = 0
for item, p in si:
    print(f"{item:<10} : ${p:.2f}")    
    t += p
t = round(t, 2)
u = float(input("\nEnter the total cost: $"))
print(f"\nActual Total: ${t:.2f}")
if round(u, 2) == t:
    print("Correct! Well done!")
else:
    print("Wrong! Better luck next time.")