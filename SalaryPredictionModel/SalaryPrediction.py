import pandas as pd  
#Panda helps to handle data in tabular form

import matplotlib.pyplot as plt 
#Matplotlib helps to visualize data

import numpy as np
#Numpy helps to handle numerical, scientfic, differential data

#Data frame is a 2-D structure,
#like a table with rows and columns

data_frame = pd.read_csv('Salary-Data.csv')


correlation = data_frame['Experience'].corr(data_frame['Salary'])
covarience = np.cov(data_frame['Experience'],data_frame['Salary'])

print(data_frame.columns)
print(data_frame.describe())
print(correlation)
print(covarience)

plt.scatter(data_frame['Experience'],data_frame['Salary'],c='red')
plt.xlabel('Experience')
plt.ylabel('Salary')
plt.title('Experince Vs Salary')
plt.show()