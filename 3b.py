import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

data=pd.read_csv("cars.csv")
plt.scatter(data['Age'],data['Price'],c='green')
plt.title("Scatter")
plt.xlabel("age")
plt.ylabel("price")
plt.show()