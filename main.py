def cube(number):
    return number**3
def divisible_by_3(number):
    if number%3==0:
       return cube(number)
    else:
        return "not possible"
num=int(input("enter a number:"))
print(divisible_by_3(num))
        

