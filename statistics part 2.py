# Normal Distribution


import numpy as np
mu = 0
sigma = 1
N = 1000
X = np.random.normal(mu,sigma,N)

# Population distribution
from scipy.stats import norm
x_values = np.arange(-5,5,0.01)
y_values = norm.pdf(x_values)
#Sample histogram with Population distribution
import matplotlib.pyplot as plt
counts, bins, ignored = plt.hist(X, 30, density = True,color = 'purple',label = 'Sampling Distribution')
plt.plot(x_values,y_values, color = 'y',linewidth = 2.5,label = 'Population Distribution')
plt.title("Randomly generating 1000 obs from Normal distribution mu = 0 sigma = 1")
plt.ylabel("Probability")
plt.legend()
plt.show()

# Linear regression :

import matplotlib.pyplot as plt
from scipy import stats

x = [3,5,7,9,34]
y = [2,6,8,10,12]
model = stats.linregress(x,y)

x_= [model.slope * xi + model.intercept for xi in x]
plt.scatter(x,y)
plt.plot(x,x_)
plt.show()

