# min1 = int(input("Введите начало диапозона: "))
# max1 = int(input("Введите конец  диапозона: "))
# if min1>max1:
#     min1, max1=max1, min1
# for i in range (max1,min1-1, -1):
#     print(i, end =" ")


# n = int(input("Сколько чисел вы хотите ввести: "))
# count = 0
# for i in range (n):
#     x = int(input("Введите число: "))
#     if x%2==0:
#         count+=1
# print(count)


# marks =[3,1,3,4,5,6,8,4,5]
# # print(marks[2])
# # for i in range(9):
# #     print(marks[i], end=" ")
# # print(marks)
# for i in range(8,-1,-1):
#     print(marks[i], end=" ")

# marks =[3,1,3,4,5,6,8,4,5]
# sum=0
# for i in range(9):
#     sum+=marks[i]
# print(sum)

# marks =[3,1,3,4,5,6,8,4,5]
# min1 = marks[0]
# max1 = marks[0]
# for i in range(9):
#     if marks[i]<min1:
#         min1=marks[i]
#     if marks[i]>max1:
#         max1=marks[i]
# print(min1, max1)

# marks =[3,1,3,4,5,6,8,4,5]
# for i in marks:
#     print(i, end = " ")

# marks =[3,1,13,4,45,121,100]
# count=0
# for i in marks:
#     if 0<i//10<=9:
#         count+=1
# print(count)

# marks =[3,1,13,4,45,121,100]
# min1 = marks[0]
# max1 = marks[0]
# min_ind = 0
# max_ind = 0
# for i in range(7):
#     if marks[i]<min1:
#         min1=marks[i]
#         min_ind =i
#     if marks[i]>max1:
#         max1=marks[i]
#         max_ind = i
# marks[min_ind],marks[max_ind]=marks[max_ind],marks[min_ind]
# print(marks)

# marks =[3,1,13,4,45,121,100,57]
# x=1
# for i in range(len(marks)//2):
#     marks[i],marks[len(marks)-x]=marks[len(marks)-x],marks[i]
#     x+=1
# print(marks)

# marks =[3,1,13,4,45,121,100,57]
# n=int(input("Введите число: "))
# flag = False
# for i in range(len(marks)):
#     if marks[i]==n:
#         flag = True
# print(flag)

# list1= [1,12,43,242,52,11,31]
# list2= [12,14,552,63,1,56,2,1,6,663,1,11]
# count =0
# for i in range(len(list1)):
#     for j in range(len(list2)):
#         if list1[i]==list2[j]:
#             count+=1
#             break
# print(count)

# list1= [1,12,43,11,31,1,12]
# count = 0
# for i in range(len(list1)):
#     for j in range(len(list1)):
#         if i==j:
#             continue
#         if list1[i]==list1[j]:
#             count+=1
#             break
# print(len(list1)-count)

# list1= [1,12,43,242,52,11,31,1,1]
# list2= [12,14,552,63,1,56,2,1,6,663,1,11]
# for i in range(len(list1)):
#     flag=False
#     for j in range(len(list2)):
#         if list1[i] == list2[j]:
#             flag=True
#             break
#     if flag:
#         for j in range(i):
#             if list1[i]==list1[j]:
#                 flag=False
#                 break
#         if flag:
#             print(list1[i], end =" ")


