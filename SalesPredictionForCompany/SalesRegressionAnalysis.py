import pandas as pd
from sklearn.linear_model import LinearRegression

data_frame = pd.read_csv('Sales-Data.csv')

x = data_frame.drop('sales',axis=1)
y = data_frame['sales']

model = LinearRegression()

model.fit(x,y)

TV = float(input("Enter amount(in dollars) spent on TV: "))
radio = float(input("Enter amount(in dollars) spent on radio: "))
newspaper = float(input("Enter amount(in dollars) spent on newspaper: "))

predictedSales = model.predict(pd.DataFrame([[TV,radio,newspaper]],columns = ['TV','radio','newspaper']))

print("Predicted Sales: ",predictedSales[0] )