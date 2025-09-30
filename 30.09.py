num = float (input ("Введите число: "))
min1 = int (input("Введите начало первого диапазона: "))
max1 = int (input("Введите конец первого диапазона: "))
min2 = int (input("Введите начало второго диапазона: "))
max2 = int (input("Введите конец второго диапазона: "))
min3 = int (input("Введите начало третьего диапазона: "))
max3 = int (input("Введите конец третьего диапазона: "))
count = 0
if min1>max1:
    min1, max1=max1, min1
if min2>max2:
    min2, max2=max2, min2
if min3>max3:
    min3, max31=max3, min3
if min1 <=num <=max1:
    count=count+1
if min2 <=num <=max2:
    count=count+1
if min3 <=num <=max3:
    count=count+1
print(count)


