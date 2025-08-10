from sklearn.model_selection import train_test_split

# ข้อมูลจำลอง
X = [[1], [2], [3], [4], [5]]
y = [1, 2, 3, 4, 5]

# แบ่งข้อมูล
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.4)
print("Train data:", X_train)
print("Test data:", X_test)