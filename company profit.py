import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.lines import lineStyles
from scipy import stats

data = pd.read_csv('Company_Profit_lyst1729240579399.csv')
df = pd.DataFrame(data)
print(df)
sns.pairplot(df)
plt.show()
# linear regression :

x = df['Profit']
y = df['Startup_Yrs_Operation']

x1 = df['Profit'].std()
print(x1)
model = stats.linregress(x,y)
y_pred = model.slope * x + model.intercept

plt.scatter(x,y,color = 'b')
plt.plot(x,y_pred,color = 'r')
plt.title("Linear Regression of Company profit")
plt.xlabel('Profit')
plt.ylabel('Startup-yr-Operation')
plt.show()