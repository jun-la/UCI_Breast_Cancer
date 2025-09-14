import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import warnings
warnings.filterwarnings('ignore')

def load_data():
    """Load the breast cancer dataset"""
    print("Loading dataset...")
    features = pd.read_csv('breast_cancer_features.csv')
    targets = pd.read_csv('breast_cancer_targets.csv')
    
    print(f"Features shape: {features.shape}")
    print(f"Targets shape: {targets.shape}")
    print(f"Target distribution:\n{targets['Diagnosis'].value_counts()}")
    
    return features, targets

def preprocess_data(features, targets):
    """Preprocess the data for machine learning"""
    print("\nPreprocessing data...")
    
    # Encode target labels (B=0, M=1)
    le = LabelEncoder()
    y = le.fit_transform(targets['Diagnosis'].values)
    
    print(f"Label mapping: {dict(zip(le.classes_, le.transform(le.classes_)))}")
    
    # Features are already numeric, just convert to numpy array
    X = features.values
    
    # Scale features for better performance
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    return X_scaled, y, scaler, le

def train_models(X_train, X_test, y_train, y_test, label_encoder):
    """Train multiple models and compare their performance"""
    print("\nTraining models...")
    
    models = {
        'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
        'Logistic Regression': LogisticRegression(random_state=42, max_iter=1000),
        'SVM': SVC(random_state=42, probability=True)
    }
    
    results = {}
    
    for name, model in models.items():
        print(f"\nTraining {name}...")
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        results[name] = {'model': model, 'accuracy': accuracy, 'predictions': y_pred}
        print(f"{name} Test Accuracy: {accuracy:.4f}")
        
        # Print confusion matrix for each model
        print(f"\n{name} Confusion Matrix:")
        print("(Rows: True labels, Columns: Predicted labels)")
        print(f"Labels: {label_encoder.classes_} -> [0, 1]")
        cm = confusion_matrix(y_test, y_pred)
        print(cm)
        print(f"True Negatives (B->B): {cm[0,0]}")
        print(f"False Positives (B->M): {cm[0,1]}")
        print(f"False Negatives (M->B): {cm[1,0]}")
        print(f"True Positives (M->M): {cm[1,1]}")
    
    return results

def evaluate_best_model(results, X_test, y_test, label_encoder):
    """Evaluate the best performing model in detail"""
    best_model_name = max(results.keys(), key=lambda k: results[k]['accuracy'])
    best_model = results[best_model_name]['model']
    best_predictions = results[best_model_name]['predictions']
    
    print(f"\n{'='*50}")
    print(f"BEST MODEL: {best_model_name}")
    print(f"{'='*50}")
    
    print(f"Test Accuracy: {results[best_model_name]['accuracy']:.4f}")
    
    print("\nClassification Report:")
    print(classification_report(y_test, best_predictions, 
                              target_names=label_encoder.classes_))
    
    print("\nConfusion Matrix:")
    cm = confusion_matrix(y_test, best_predictions)
    print(cm)
    
    # Feature importance for Random Forest
    if best_model_name == 'Random Forest':
        feature_names = [f'feature_{i}' for i in range(X_test.shape[1])]
        importances = best_model.feature_importances_
        feature_importance = pd.DataFrame({
            'feature': feature_names,
            'importance': importances
        }).sort_values('importance', ascending=False)
        
        print("\nTop 10 Most Important Features:")
        print(feature_importance.head(10))
    
    return best_model, best_model_name

def main():
    print("Breast Cancer Diagnosis Prediction")
    print("="*40)
    
    # Load data
    features, targets = load_data()
    
    # Preprocess data
    X, y, scaler, label_encoder = preprocess_data(features, targets)
    
    # Split data
    print(f"\nSplitting data (80% train, 20% test)...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"Training set size: {X_train.shape[0]}")
    print(f"Test set size: {X_test.shape[0]}")
    
    # Train models
    results = train_models(X_train, X_test, y_train, y_test, label_encoder)
    
    # Evaluate best model
    best_model, best_name = evaluate_best_model(results, X_test, y_test, label_encoder)
    
    print(f"\n{'='*50}")
    print("MODEL COMPARISON SUMMARY")
    print(f"{'='*50}")
    for name, result in results.items():
        print(f"{name}: {result['accuracy']:.4f}")
    
    print(f"\nBest Model: {best_name} with {results[best_name]['accuracy']:.4f} accuracy")

if __name__ == "__main__":
    main()