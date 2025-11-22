name = input("Enter name: ")
m1 = float(input("Enter mark 1: "))
m2 = float(input("Enter mark 2: "))
m3 = float(input("Enter mark 3: "))

if any(m < 0 or m > 100 for m in [m1, m2, m3]):
    print("Error: Marks must be between 0 and 100")
else:
    total = m1 + m2 + m3
    avg = total / 3
    if avg >= 90: grade = 'A'
    elif avg >= 75: grade = 'B'
    elif avg >= 60: grade = 'C'
    else: grade = 'D'
    print(total, avg, grade)