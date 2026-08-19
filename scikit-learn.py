import sklearn
print(sklearn .__version__)
from sklearn.linear_model import LinearRegression
import numpy as np
x=np.array([[1],[2],[3],[4]])
y=np.array([2,4,5,6,6])
model= LinearRegression()
model.fit(x,y)
print("prediction for 5:",model.predict([[5]]))

