# list1 = [2,34,2,1,3,45,342,424,2,45]
# for i in list1:
#      print(i, end = " ")
# print()
# for i in range(len(list1)):
#     print(list1[i], end =" ")
# print()
# print(list1)


# for i in range(len(list1)):
#     if list1[i]%2:
#         list1[i]=0
# print(list1)

# list1 = [2,34,2,1,3,45,342,424,2,45]
# for i in range(len(list1)):
#     flag=False
#     for j in range(len(list1)-i):
#         if list1[i] == list1[j]:
#             flag=True
#             break
#         print(list1[j])

# list1 = [2,34,2,1,3,45,342,424,2,45]
# for i in range(len(list1)):
#     flag = False
#     for j in range(len(list1)):
#         if i==j:
#             continue
#         if list1[i]==list1[j]:
#             flag = True
#             break
#     if flag:
#         for j in range(i):
#             if list1[i] == list1[j]:
#                 flag=False
#                 break
#         if flag:
#             print(list1[i], end =" ")

# list1 = [2,34,2,1,3,45,342,424,2,45]
# def _summa(_list):
#     _sum=0
#     for i in _list:
#         _sum+=i
#     print(_sum)
#
# _summa(list1)

# list1 = [2,34,2,1,3,45,342,424,2,45]
# def chet(_list):
#     for i in range(len(_list)):
#         if _list[i]%2==0:
#             _list[i]=0
#
#
# print(list1)
# chet(list1)
# print(list1)


# a = int(input("Введите 1ое число: "))
# b = int(input("Введите 2ое число: "))
# def max_change(a,b):
#     if a>b:
#         a=0
#     else:
#         b=0
#     print(a,b)
#
# print(a,b)
# max_change(a,b)
# print(a,b)

# list1 = [2,34,2,1,3,45,342,424,2,45]
# a = int(input("Введите число: "))
#
# def elem_in_list(_list, a):
#     count=0
#     for i in _list:
#         if i==a:
#             count+=1
#     print(count)
#
# elem_in_list(list1, a)


# import random
#
# def create_rand_list(size, _min, _max):
#     _list=[]
#     for i in range(size):
#         _list.append(random.randint(_min,_max))
#     return _list
#
# list1 = create_rand_list(8, 10, 99)
# print(list1)

list1 = [2,34,2,1,3,45,342,424,2,45]
a= int(input("Введите число: "))
def remove_elem_list(_list, a):
    for i in range(len(_list)):
        if _list[i]==a:
            _list.remove(_list[i])
    return (_list)


remove_elem_list(list1,a)
print(list1)