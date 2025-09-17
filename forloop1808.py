# 1. Print numbers from 100 to 0 in reverse which are divisible by 5

# for i in range(100, -1, -1):
#     if i % 5 ==0:

#      print(i, end=" ")
# print("/n")


# 2. is  palindrome or not

# def palindrome(s):
#     left = 0
#     right = len(s) - 1

#     while left < right:
#         if s[left] != s[right]:
#             print("Not Palindrome")
#             return
#         left += 1
#         right -= 1

#     print("Palindrome")
# palindrome("racecar")
# palindrome("Enfield")





# 3. To print tables in reverse
def reverse_table(n):
    for i in range(10, 0, -1):  # from 10 down to 1
        print(f"{n} x {i} = {n*i}")
print("tables of 3")
reverse_table(3)
