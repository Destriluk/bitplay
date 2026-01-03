print("******Print binary and count******")

def numberofBits(n):
    ones = 0
    zeros = 0
    original = n

    while n > 0:
        if (n & 1) == 1:
            ones += 1
        else:
            zeros += 1
        n >>= 1

    print("Your number in binary is :", bin(original)[2:])
    print("The number of ones is :", ones)
    print("the number of zeros os :", zeros)

number = int(input("Enter your number :"))
numberofBits(number)