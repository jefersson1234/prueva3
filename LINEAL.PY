import matplotlib.pyplot as plt #visualizar
import numpy as np #calculo de álgebra lineal 

#declarar vectores 
x = [173,171,189,181] ## arreglo de las estructuras 
y = [81,72,96,94] ##arreglo de peso

#terminos
x_ones = np.c_[np.ones(4),x]

#print(x_ones)

#print(x_ones)

#aplicar la ecuación normal
zeta = np.linalg.inv(x_ones. T .dot(x_ones)).dot(x_ones.T).dot(y)
#print(zeta)
#print(zeta)
#dibujar los puntos de la tabla 
plt.scatter(x,y,s = 40,c= '#06d6a0')

#dibujar la línea
x_lim = [170,190]
x_lim_ones = np.c_[np.ones(2),x_lim]
y_lim = x_lim_ones.dot(zeta)
plt.plot(x_lim,y_lim,'r-')

#colocar etiquetas al gráfico
plt.axis([170,190,70,100])
plt.xlabel('altura')
plt.ylabel('peso')
plt.title('altura x peso')
plt.grid()

# predecir el peso de david
peso_David = zeta[0] + (zeta[1]*179)
print(peso_David)













