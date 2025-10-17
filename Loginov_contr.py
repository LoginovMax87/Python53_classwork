# #1
# a= int(input("Введите 1-ое число: "))
# b= int(input("Введите 2-ое число: "))
# c= int(input("Введите 3-е число: "))
# d= int(input("Введите 4-ое число: "))
# _min = a
# if  b<_min: _min=b
# if  c<_min: _min=c
# if d<_min:_min =c
#
# print(_min)


# 4
# count = 0
# summa = 0
# while True:
#     num = int(input("Введите число: "))
#     if num != 0:
#         summa += num
#         count += 1
#     else:
#         break
# print(summa/count)


# #5
# import random
# list1 = [0,6,4,3,2,1,1,1,1,1]
# a = int(input("Введите начало диапазона: "))
# b = int(input("Введите конец диапазона: "))
# for i in range(len(list1)):
#     list1[i]= random.randint(a,b)
# print(list1)

# #6
# list1 = [12,133,12,0,123,3,1]
# index_min=0
# _min = list1[0]
# for i in list1:
#     for j in list1:
#     if i==j:
#         continue
#
# print(index_min)


# #7
# list1 = [12,133,12,0,123,3,1]
# list2 = [0,0,0,0,0,0,0]
# for i in range(len(list1)):
#     list2[i]=list1[i]
# print (list1)
# print(list2)

# #3
# n = int (input("Введите сторону квадрата: "))
# for i in range(n):
#     for j in range (i):
#         print(" ", end="")
#     for j in range(n-i):
#         print("*", end="")
#     print()

8
list1 = [12,133,12,0,123,3,1]
n = int(input("Введите добавляемый элемент: "))
poz = int(input("Введите номер позиции: "))
def add_item(_list1,n,poz):
    _list2 = []
    for i in range(poz):
        _list2.append(_list1[i])
    _list2.append(n)

    print (_list2)

add_item(list1,n,poz)



# #9
# import random
# size = int(input("Введите количество элементов списка: "))
# _min = int(input("Введите начало диапазона: "))
# _max = int(input("Введите конец диапазона: "))
# def create_random_list(size, _min, _max):
#     _list = []
#     for i in range(size):
#         _list.append(random.randint(_min, _max))
#     return _list
# list1 = create_random_list(size, _min, _max)
# print(list1)


#2