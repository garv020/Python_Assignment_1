#Question 1
def AddTwoNumbers(A, B):
    return A + B
res1= AddTwoNumbers(2, 5)
print(res1)


#Question 2
def Is_Valid(A, B):
    if A < 10 and A > B:
        return True
    else:
        return False
res2 = Is_Valid(5, 3)
print(res2)


#Question 3
def Check(A, B):
    if A % 10 == 0 or B % 10 == 0:
        return True
    else:
        return False
res3 = Check(10, 7)
print(res3)


#Question 4
def First_Digit(N):
    return N // 1000
res4 = First_Digit(1234)
print(res4)


#Question 5
def Last_Digit(N):
    return N % 10
res5 = Last_Digit(1234)
print(res5)


#Question 6
def Find_the_remainder(A, B):
    return B % A
res6 = Find_the_remainder(3, 10)
print(res6)


#Question 7
def Multiply_two_number(A, B):
    return A * B
res7 = Multiply_two_number(3, 4)
print(res7)


#Question 8
def Sum(A, B, C):
    return A + B + C
def Average(A, B, C):
    return round((A + B + C) / 3, 2)
res8 = Sum(3, 4, 5)
print(res8)
res9 = Average(3, 4, 5)
print(res9)
