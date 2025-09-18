print('задание 1')
a = input("введите первое число ")
b = input("введите второе число ")
a10 = int(a, 2)
b10 = int(b, 2)
c = a10 + b10
c = bin(c)
print("ответ: ", c[2::])

print('задание 2')
kedw = 0
colnum = int(input('введите номер колонны: '))
keys = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26']
val = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
di = dict(zip(keys, val))
if colnum < 27:
    colnum = str(colnum)
    res = di.get(colnum)
    print(res)
elif colnum < 703:
    j = colnum // 26
    k = colnum - 26*j
    if k == 0:
        j = 26
        j = str(j)
        res1 = di.get(j)
        res0 = res1+res1
        print(res0)
    else:
        j = str(j)
        k = str(k)
        res1 = di.get(j)
        res2 = di.get(k)
        res0 = res1+res2
        print(res0)