import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

from xgboost import XGBClassifier

# ---------------------------------------------------
# LOAD DATASET
# ---------------------------------------------------

df = pd.read_csv(
    "data/creditcard.csv"
)

# ---------------------------------------------------
# FEATURES & TARGET
# ---------------------------------------------------

X = df.drop(
    "Class",
    axis=1
)

y = df["Class"]

# ---------------------------------------------------
# SCALE FEATURES
# ---------------------------------------------------

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

# ---------------------------------------------------
# TRAIN TEST SPLIT
# ---------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# ---------------------------------------------------
# MODEL
# ---------------------------------------------------

model = XGBClassifier(

    n_estimators=100,

    max_depth=6,

    learning_rate=0.1,

    objective='binary:logistic',

    eval_metric='logloss',

    random_state=42
)

# ---------------------------------------------------
# TRAIN MODEL
# ---------------------------------------------------

model.fit(
    X_train,
    y_train
)

# ---------------------------------------------------
# EVALUATE
# ---------------------------------------------------

y_pred = model.predict(
    X_test
)

accuracy = accuracy_score(
    y_test,
    y_pred
)

print(
    f"Accuracy: {accuracy:.4f}"
)

# ---------------------------------------------------
# SAVE MODEL
# ---------------------------------------------------

joblib.dump(
    model,
    "model/fraud_model.pkl"
)

joblib.dump(
    scaler,
    "model/scaler.pkl"
)

print("Model Saved Successfully")