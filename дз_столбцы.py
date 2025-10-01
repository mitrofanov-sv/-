
import numpy as np
import matplotlib.pyplot as plt
x = ['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023']
y = [2362, 2319, 2312, 2226, 2094, 1785, 1422, 1330, 1263]

plt.bar(x, y, label='Данные rusdtp.ru', alpha=0.5 )
plt.xlabel('Год')
plt.ylabel('Кол-во ДТП')
plt.title('Количество ДТП в Оренбургской области')
plt.legend(loc='upper right')
plt.show()