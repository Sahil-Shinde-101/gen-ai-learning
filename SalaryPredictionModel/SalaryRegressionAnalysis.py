import pandas as pd
from sklearn.linear_model import LinearRegression

data_frame = pd.read_csv('Salary-Data.csv')

x = data_frame.drop('Salary',axis=1)
#We are using drop since independent variable should be two dimension array

y = data_frame['Salary']

model = LinearRegression()
#Planning to use equation y = mx + c where m is slope/coefficient and c is intercept
#once model get the value of m and c, we say that model is trained

model.fit(x,y)

experience = int(input("Enter experience: "))

salaries = model.predict(pd.DataFrame([experience],columns=['Experience']))

print("Predicted Salary of an employee with",experience,"years of experience is: ",salaries[0])

m = model.coef_[0]
c = model.intercept_
salary = m*experience + c

print("Salary of an employee with",experience,"years of experience using formula is: ",salary)
