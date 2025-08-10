from sklearn.linear_model import LinearRegression

# ข้อมูล
X = [[1], [2], [3], [4], [5]]
y = [1, 2, 3, 4, 5]

# สร้างโมเดล Linear Regression
model = LinearRegression()
model.fit(X, y)

# ทำนายผล
predictions = model.predict([[6]])

print("Prediction for 6:", predictions[0])