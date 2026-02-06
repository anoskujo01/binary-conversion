decimal_num = int(input("Enter a decimal number: "))
binary_code = bin(decimal_num)[2:]
print(f"Binary: {binary_code}")


def manual_decimal_to_binary(n):
    if n == 0: return "0"
    binary = ""
    while n > 0:
        binary = str(n % 2) + binary  
        n //= 2                      
    return binary

print(f"Manual Logic Result: {manual_decimal_to_binary(decimal_num)}")