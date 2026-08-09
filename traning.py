import pandas as pd
import numpy as np
import pickle

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error
from sklearn.model_selection import RandomizedSearchCV


# --------------------------------
# 1. Load Dataset
# --------------------------------
df = pd.read_csv("Data/Real-Data/Real_Combine.csv")

# Remove column whitespace
df.columns = df.columns.str.strip()

print("Dataset shape before cleaning:", df.shape)

# --------------------------------
# 2. Remove Missing Values
# --------------------------------
df = df.dropna()

print("Dataset shape after cleaning:", df.shape)


# --------------------------------
# 3. Feature / Target Split
# --------------------------------
target_column = "PM 2.5"

X = df.drop(target_column, axis=1)
y = df[target_column]


# --------------------------------
# 4. Train Test Split
# --------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.3,
    random_state=42
)


# --------------------------------
# 5. Model
# --------------------------------
rf = RandomForestRegressor()


param_grid = {
    "n_estimators": [200, 400, 600],
    "max_depth": [10, 15, 20],
    "max_features": ["sqrt", "log2"],
    "min_samples_split": [2, 5],
    "min_samples_leaf": [1, 2]
}


random_search = RandomizedSearchCV(
    rf,
    param_distributions=param_grid,
    n_iter=10,
    cv=5,
    verbose=2,
    random_state=42,
    n_jobs=-1
)


# --------------------------------
# 6. Train
# --------------------------------
print("Training model...")

random_search.fit(X_train, y_train)

model = random_search.best_estimator_

print("Best Parameters:", random_search.best_params_)


# --------------------------------
# 7. Evaluation
# --------------------------------
pred = model.predict(X_test)

print("R2 Score:", r2_score(y_test, pred))
print("RMSE:", np.sqrt(mean_squared_error(y_test, pred)))


# --------------------------------
# 8. Save Model
# --------------------------------
with open("random_forest_regression_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved successfully!")