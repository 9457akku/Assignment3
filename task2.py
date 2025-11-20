import math as m


def cal_sqrt(num):
    return m.sqrt(num)

def cal_log(num):
    return m.log(num)


def cal_sine(num):
    return m.sin(num)


num = int(input("Enter a number: "))
print(f"Square root: {cal_sqrt(num)}")
print(f"Square root: {cal_log(num)}")
print(f"Square root: {cal_sine(num)}")