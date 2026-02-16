import os
import pickle
import pandas as pd

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from kneed import KneeLocator


def _here(*parts: str) -> str:
    """Build an absolute path relative to this file."""
    return os.path.abspath(os.path.join(os.path.dirname(__file__), *parts))


def load_data():
    """
    Step 1: Load data from CSV.
    Expects: dags/data/file.csv
    Returns: pandas DataFrame
    """
    csv_path = _here("..", "data", "file.csv")
    df = pd.read_csv(csv_path)
    print(f"Loaded data: {csv_path} shape={df.shape}")
    return df


def data_preprocessing(df: pd.DataFrame):
    """
    Step 2: Preprocess:
    - keep numeric columns
    - drop NA
    - standardize features
    Returns: numpy array
    """
    numeric_df = df.select_dtypes(include=["number"]).dropna()
    scaler = StandardScaler()
    X = scaler.fit_transform(numeric_df.values)
    print(f"Preprocessed data: numeric_shape={numeric_df.shape}, X_shape={X.shape}")
    return X


def build_save_model(X, filename: str):
    """
    Step 3: Compute SSE for k=1..10 for elbow method.
    Also saves a sample KMeans model artifact to dags/model/<filename>.
    Returns: SSE list
    """
    model_dir = _here("..", "model")
    os.makedirs(model_dir, exist_ok=True)

    sse = []
    ks = range(1, 11)
    for k in ks:
        km = KMeans(n_clusters=k, random_state=42, n_init=10)
        km.fit(X)
        sse.append(km.inertia_)

    model_path = os.path.join(model_dir, filename)
    sample_k = 3 if len(list(ks)) >= 3 else 1
    sample_model = KMeans(n_clusters=sample_k, random_state=42, n_init=10).fit(X)
    with open(model_path, "wb") as f:
        pickle.dump(sample_model, f)

    print(f"Saved sample model to: {model_path}")
    print(f"SSE (k=1..10): {sse}")
    return sse


def load_model_elbow(filename: str, sse):
    """
    Step 4: Load saved model artifact and compute optimal k using KneeLocator.
    Returns: optimal k
    """
    model_path = _here("..", "model", filename)
    with open(model_path, "rb") as f:
        _ = pickle.load(f)
    print(f"Loaded model from: {model_path}")

    ks = list(range(1, len(sse) + 1))
    knee = KneeLocator(ks, sse, curve="convex", direction="decreasing")
    optimal_k = knee.knee

    print(f"Optimal number of clusters (elbow): {optimal_k}")
    return optimal_k
