# Exercise 1：Find all the factors of x
x = 52633
for i in range(2, x):
    if x % i == 0:
        print(i)

# Exercise 2：Encapsulate the logic in a function
def print_factor(x):
    for i in range(2, x):
        if x % i == 0:
            print(f"the factors of {x}：{i}")

# Exercise 3：Apply the function to find all factors of the numbers in a list
l = [52633, 8137, 1024, 999]
for num in l:
    print_factor(num)