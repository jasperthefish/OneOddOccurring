# Write a Program to find the element not making a pair.

# lst_length = int(input("Enter an integer list length: "))
# lst = []
# odd_lst = []

# while lst_length <= 0:
#     print("Enter a valid list length.")
#     lst_length = int(input("Enter an integer list length: "))

# for i in range(1, lst_length+1):
#     value = int(input("Enter an integer: "))
#     lst.append(value)

# for j in range(1, lst_length + 1):
#     temp = 0 ^ lst[j-1]
#     if temp == 1:
#         odd_lst.append(lst[j-1])
#     else:
#         pass

# print(f"The integers occuring an odd number of times are {odd_lst}.")


def find_one_odd_occuring(arr):
    result = 0
    for num in arr:
        result ^= num
    return result

lst = [2, 3, 5, 4, 5, 3, 4]
print(find_one_odd_occuring(lst))



