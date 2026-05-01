import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib


def train_basic_model():

    data = {
        'duration': [0, 0, 2, 0, 10, 0],
        'src_bytes': [100, 150, 3000, 120, 5000, 80],
        'dst_bytes': [200, 250, 0, 180, 0, 50],
        'wrong_fragment': [0, 0, 3, 0, 3, 0],
        'label': [0, 0, 1, 0, 1, 0]
    }
    df = pd.DataFrame(data)

    X = df.drop('label', axis=1)
    y = df['label']

    model = RandomForestClassifier()
    model.fit(X, y)

    joblib.dump(model, 'threat_model.pkl')
    print("Model trained successfully!")


if __name__ == "__main__":
    train_basic_model()
