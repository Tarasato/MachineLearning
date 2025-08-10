import pandas as pd
import numpy as np
# สร้าง DataFrame ด้วย pandas
data = {'Name': ['Alice', 'Bob', 'Charlie'], 'Age': [25, 30, 35]}
df = pd.DataFrame(data)
print(df)
# สร้าง array ด้วย numpy
arr = np.array([1, 2, 3, 4])
print(np.mean(arr)) # หาค่าเฉลี่ยของ array