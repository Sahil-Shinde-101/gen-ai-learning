import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

data_frame = pd.read_csv('Sales-Data.csv')

print(data_frame.info())
print(data_frame.columns)
print(data_frame.describe())

plt.subplot(2,2,1)
plt.scatter(data_frame['TV'],data_frame['sales'],c='red')
plt.xlabel('TV(in dollars)')
plt.ylabel('sales(in dollars)')
plt.title('TV Vs sales')

plt.subplot(2,2,2)
plt.scatter(data_frame['radio'],data_frame['sales'],c='green')
plt.xlabel('radio(in dollars)')
plt.ylabel('sales(in dollars)')
plt.title('radio Vs sales')

plt.subplot(2,2,3)
plt.scatter(data_frame['newspaper'],data_frame['sales'],c='yellow')
plt.xlabel('newspaper(in dollars)')
plt.ylabel('sales(in dollars)')
plt.title('newspaper Vs sales')

plt.tight_layout()

plt.show()