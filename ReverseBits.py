#write a Program to reverse all bits present in a number and print a newly formed number.
def reverse_bits(n):
    result = 0
    while n > 0:
        result = (result << 1) | (n & 1)
        n >>= 1
    return result

print("Enter a number:")
num = int(input())
reversed_num = reverse_bits(num)
print("Reversed bits number is:", reversed_num)
