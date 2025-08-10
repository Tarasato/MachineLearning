from sklearn.neighbors import KNeighborsClassifier

# ข้อมูลจำลอง
X = [[0], [1], [2], [3], [4]]
y = [0, 0, 1, 1, 1]

# สร้างโมเดล KNN
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X, y)

# ทำนายผลลัพธ์ใหม่
prediction = knn.predict([[1.5]])

print("Prediction for 1.5:", prediction[0])