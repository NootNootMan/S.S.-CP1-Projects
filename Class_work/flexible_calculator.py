# SS Flexible calculator
import math

def calculate(op, nums):
    if op == "sum":
        return sum(nums)
    elif op == "average":
        return sum(nums) / len(nums)
    elif op == "product":
        return math.prod(nums)
    elif op == "min":
        return min(nums)
    elif op == "max":
        return max(nums)

nums = []

while True:
    x = input("Enter a number (or done): ").lower().strip()
    if x == "done":
        break
    try:
        nums.append(float(x))
    except:
        print("not a number, try again")

if len(nums) == 0:
    print("you didnt enter any numbers")
else:
    op = input("What do you want to do? (average, product, sum, min, max): ").lower().strip()
    
    while op not in ["average", "product", "sum", "min", "max"]:
        print("invalid choice")
        op = input("What do you want to do? (average, product, sum, min, max): ").lower().strip()
        
    ans = calculate(op, nums)
    print(op + ":", ans)
