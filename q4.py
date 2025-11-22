speeds = []
for i in range(12):
    speeds.append(float(input("Enter speed: ")))

avg = sum(speeds) / 12

if avg < 40:
    print("Slow")
elif avg <= 80:
    print("Normal")
else:
    print("Fast")