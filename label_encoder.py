import pandas as pd;
from sklearn.preprocessing import LabelEncoder

data = pd.DataFrame({
    'Satisfaction': ['Low', 'High', 'Medium', 'Low', 'High'],
    'Score': [3, 8, 5, 2, 9]
})

lb= LabelEncoder()
data['satisfaction_encoded'] = lb.fit_transform(data['Satisfaction'])
print(data.head())

satisfaction_order={'Low':2, 'Medium':1, 'High':0}
data['satisfaction_encoded']=data['Satisfaction'].map(satisfaction_order)
print(data.head())