def gcd(a: int, b: int) -> int:

    if a == 0 and b == 0:
        print("Both numbers are 0. gcd is undefined")
        return none

    a = abs(a)
    b = abs(b)

    if b == 0:
        return a

    return gcd(b, a%b)


#test cases
print(gcd(54, 24))
print(gcd(48, 18))
print(gcd(101, 10))
