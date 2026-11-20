#Continue statement 
#Continue statement by using "For-Loop"
n = int(input("Enter the range: "))

for i in range(1, n + 1):
    if i == 5:
        continue
    print(i)

#Continue statement by using "While-Loop"
    n = int(input("Enter the range: "))
i = 1
while i <= n:
    if i == 5:
        i += 1
        continue
    print(i)
    i += 1