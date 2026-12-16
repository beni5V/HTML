input ("n & (n-1) clears the rightmost set bit. Press Enter")
print ("12 & 11=", 12 & 11, "binary:", bin(12 & 11)[2:])
print ("8 & 7=", 8 & 7)

n = int(input("Enter a number (Try 4 or 6): "))
guess = input("Is" + str(n) + " a power of 2? (y/n): ")
input("Power a 2: n & (n-1) == 0 means only one bit is ON. Press Enter")
if n> 0 and (n & (n - 1)) == 0:
    print("", n, "binary:", bin(n)[2:], "is a power of 2: Yes your guess:", guess)
else:
    print("", n, "binary:", bin(n)[2:], "is a power of 2: No your guess:", guess)