#Break Statement by using "For-Loop"
n = int(input("Enter the range: "))
for i in range(1, n + 1):
    if i == 5:
        break
    print(i)
print("Loop terminated")

#Break statement by using While-Loop
n = int(input("Enter the range: "))
i = 1
while i <= n:
    if i == 5:
        break
    print(i)
    i += 1
print("Loop terminated")