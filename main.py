row = int(input("Enter the no. of rows in the triangle: "))
space = row - 1

for i in range(1, row + 1):
    for j in range(space):
        print(" ", end=" ")
    for k in range(i):
        print("^", end=" ")
    print()
    space = space - 1
