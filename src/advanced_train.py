import pandas as pd
import joblib
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.ensemble import IsolationForest
from sklearn.metrics import accuracy_score

from xgboost import XGBClassifier

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------

df = pd.read_csv(
    "data/creditcard.csv"
)

X = df.drop(
    "Class",
    axis=1
)

y = df["Class"]

# ---------------------------------------------------
# SCALE
# ---------------------------------------------------

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

# ---------------------------------------------------
# SPLIT
# ---------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled,
    y,
    test_size=0.2,
    random_state=42
)

# ===================================================
# XGBOOST MODEL
# ===================================================

xgb_model = XGBClassifier(
    n_estimators=100,
    max_depth=6,
    learning_rate=0.1,
    eval_metric="logloss"
)

xgb_model.fit(
    X_train,
    y_train
)

# ===================================================
# RANDOM FOREST
# ===================================================

rf_model = RandomForestClassifier(
    n_estimators=100
)

rf_model.fit(
    X_train,
    y_train
)

# ===================================================
# ISOLATION FOREST
# ===================================================

iso_model = IsolationForest(
    contamination=0.001
)

iso_model.fit(X_train)

# ===================================================
# DEEP LEARNING MODEL
# ===================================================

dl_model = Sequential()

dl_model.add(
    Dense(
        64,
        activation="relu",
        input_shape=(30,)
    )
)

dl_model.add(
    Dense(
        32,
        activation="relu"
    )
)

dl_model.add(
    Dense(
        1,
        activation="sigmoid"
    )
)

dl_model.compile(
    optimizer="adam",
    loss="binary_crossentropy",
    metrics=["accuracy"]
)

dl_model.fit(
    X_train,
    y_train,
    epochs=5,
    batch_size=64,
    verbose=1
)

# ===================================================
# SAVE MODELS
# ===================================================

joblib.dump(
    xgb_model,
    "model/xgb_model.pkl"
)

joblib.dump(
    rf_model,
    "model/rf_model.pkl"
)

joblib.dump(
    iso_model,
    "model/iso_model.pkl"
)

dl_model.save(
    "model/dl_model.h5"
)

joblib.dump(
    scaler,
    "model/scaler.pkl"
)

print("Advanced Models Saved")