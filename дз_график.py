import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
x = ['Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь', 'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь']
y1 = [-14, -15, -9, 9, 7, 17, 17, 14, 9, 3, -2, -7]
y2 = [-11, -8, -2, 18, 17, 28, 27, 23, 20, 12, 1, -5]
plt.plot(x, y1, color='blue', marker='o', markersize=8)
plt.plot(x, y2, color='orange', marker='^', markersize=8)
og = plt.gca()
og.set_xlim(0, 11)
og.set_ylim(-30, 40)
og.set_yticks([-30, -20, -10, 0, 10, 20, 30, 40])
og.yaxis.set_minor_locator(ticker.MultipleLocator(5))  
plt.xlabel('Месяц')
plt.ylabel('Температура в градусах Цельсия')
plt.title('Среднегодовая температура в Оренбурге')
plt.grid(True, which='major', axis='both', linestyle='dashed')

plt.show()