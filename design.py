import matplotlib.pyplot as plt
x=[1,2,3,4,5,6,7]
y=[i**2 for i in x]
plt.plot(x, y, color = "cyan", marker='o')
plt.title("square function model")
plt.xlabel('input')
plt.ylabel('output')
plt.show()