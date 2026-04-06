import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder, FunctionTransformer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression


def load_data(path):
    return pd.read_csv(path)


def clean_data(df):
    df = df.copy()

    if "customerID" in df.columns:
        df = df.drop(columns=["customerID"])

    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df["TotalCharges"] = df["TotalCharges"].fillna(df["TotalCharges"].median())

    if "Churn" in df.columns:
        df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})

    return df


def feature_engineering(df):
    df = df.copy()

    df["AvgCharges"] = df["TotalCharges"] / (df["tenure"] + 1)

    services = [
        "PhoneService", "MultipleLines", "OnlineSecurity", "OnlineBackup",
        "DeviceProtection", "TechSupport", "StreamingTV", "StreamingMovies"
    ]

    df["NumServices"] = df[services].apply(lambda x: sum(x == "Yes"), axis=1)

    return df


def full_preprocess(df):
    df = clean_data(df)
    df = feature_engineering(df)
    return df


def split_data(df):
    X = df.drop(columns=["Churn"])
    y = df["Churn"]

    return train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)


def build_preprocessor():
    num_cols = [
        "tenure", "MonthlyCharges", "TotalCharges", "AvgCharges", "NumServices"
    ]

    cat_cols = [
        "gender", "Partner", "Dependents", "PhoneService", "MultipleLines", "InternetService", "OnlineSecurity", "OnlineBackup", "DeviceProtection", "TechSupport", "StreamingTV", "StreamingMovies", "Contract", "PaperlessBilling", "PaymentMethod"
    ]

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), num_cols),
            ("cat", OneHotEncoder(drop="first", handle_unknown="ignore"), cat_cols)
        ]
    )

    return preprocessor


def build_model():
    return LogisticRegression(
        solver="saga", C=0.5, l1_ratio=0.5, class_weight="balanced",
        max_iter=5000, random_state=42
    )


def build_pipeline(preprocessor, model):
    return Pipeline([
        ("feature_engineering", FunctionTransformer(
            full_preprocess, validate=False)),
        ("preprocess", preprocessor),
        ("model", model)
    ])


def train_pipeline(pipeline, X_train, y_train):
    pipeline.fit(X_train, y_train)
    return pipeline


def save_artifacts(pipeline, threshold):
    joblib.dump(pipeline, "models/final_model.pkl")
    joblib.dump(threshold, "models/threshold.pkl")


def main():
    df = load_data("data/telco_customer_churn.csv")

    X_train, X_test, y_train, y_test = split_data(df)

    preprocessor = build_preprocessor()
    model = build_model()
    pipeline = build_pipeline(preprocessor, model)

    pipeline = train_pipeline(pipeline, X_train, y_train)

    threshold = 0.40
    save_artifacts(pipeline, threshold)

    print("Model trained and saved successfully!")


if __name__ == "__main__":
    main()
