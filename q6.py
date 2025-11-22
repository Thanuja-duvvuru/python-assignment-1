while True:
    name = input("Enter name or stop: ")
    if name.lower() == "stop":
        break
    salary = float(input("Enter salary: "))
    total = salary + salary*0.20 + salary*0.10
    print(name, total)