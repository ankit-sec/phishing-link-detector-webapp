import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load dataset
data = pd.read_csv("phishing_dataset.csv")
data.columns = data.columns.str.strip()  # remove spaces

# Feature extraction
def extract_features(url):
    features = []
    features.append(int(url.startswith("https")))
    features.append(int("@" in url))
    features.append(len(url))
    features.append(int("-" in url or any(c.isdigit() for c in url)))
    features.append(url.count('.'))
    return features

# Prepare X and y
X = data['url'].apply(extract_features).tolist()
y = data['status'].tolist()

# Train model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=200, max_depth=10, random_state=42)
model.fit(X_train, y_train)

# Save model
with open("phishing_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Model trained and saved!")
