# Student: Nukri Nazghaidze
# Homework - 5

# Task 1 ___________

n = int(input("შეიყვანეთ რიცხვი: "))
fact = 1

for i in range(1, n + 1):
    fact = fact * i

print(fact)


# Task 2 ____________

for i in range(1, 10):
    for j in range(1, 10):
        print(i, "*", j, "=", i * j)

# Task 3 ___________

money = 50
print("გადასახდელი ღირებულება: ", money)

while money > 0:
    bill = int(input("შეიტანეთ კუპიურა (5, 10 ან 20): "))

    if bill == 5 or bill == 10 or bill == 20:
        money = money - bill
        if money > 0:
            print("დარჩა გადასახდელი: ", money)
    else:
        print("შეიტანეთ ვალიდური კუპიურა!")

print("ხურდა:", -money)