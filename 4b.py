import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

data=pd.read_csv("csv")
c=data["Car"]
d=data["Sales"]
#fig=plt.figure(figsize=(10,7))
plt.pie(d,labels=c,labeldistance=1,autopct='%1.1f%%')
plt.show()