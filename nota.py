from sklearn.linear_model import LinearRegression

X = [[1],[2],[3],[4]]
Y = [10,12,15,18]

modelo = LinearRegression()
modelo.fit(X,Y)

print(modelo.predict([[4]]))