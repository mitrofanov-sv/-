import numpy as np
import matplotlib.pyplot as plt
cpf = [97775,  103408,  97937]
plt.pie(cpf, labels = ['Декабрь', 'Январь', 'Февраль'], autopct='%1.f%%')
plt.title('Отношение рождаемости в России по месяцам (зима 2023-2024)')
plt.show()