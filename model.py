import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

# Load data
df = pd.read_csv("data/HR_Attrition.csv")

# Encode target
df['Attrition'] = df['Attrition'].map({'Yes': 1, 'No': 0})

# Pilih fitur numerik saja
features = [
    'Age',
    'MonthlyIncome',
    'YearsAtCompany',
    'JobSatisfaction'
]

X = df[features]
y = df['Attrition']

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Scaling
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)

# Model
model = SVC(
    kernel='rbf',
    probability=True,
    class_weight='balanced'
)

model.fit(X_train, y_train)

# Save
pickle.dump(model, open("svm_model.pkl", "wb"))
pickle.dump(scaler, open("scaler.pkl", "wb"))

print("Model berhasil dilatih dengan 4 fitur")
