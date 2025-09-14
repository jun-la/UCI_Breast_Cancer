# Breast Cancer Wisconsin Diagnostic Dataset

A machine learning project for breast cancer diagnosis prediction using the UCI Breast Cancer Wisconsin (Diagnostic) dataset.

## Dataset Overview

- **Source**: [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic)
- **Cases**: 569 breast cancer cases
- **Features**: 30 real-valued features computed from digitized images
- **Target**: Diagnosis (M = Malignant, B = Benign)
- **Distribution**: 357 Benign, 212 Malignant

## Features

The dataset contains 30 features computed from fine needle aspirate (FNA) images:

### Feature Groups (10 features each)
1. **Mean values** (features 1-10)
2. **Standard error** (features 11-20) 
3. **Worst/largest values** (features 21-30)

### Feature Types
- **Radius**: Mean distance from center to perimeter points
- **Texture**: Standard deviation of gray-scale values
- **Perimeter**: Cell nucleus perimeter
- **Area**: Cell nucleus area
- **Smoothness**: Local variation in radius lengths
- **Compactness**: (perimeter² / area - 1.0)
- **Concavity**: Severity of concave portions
- **Concave Points**: Number of concave portions
- **Symmetry**: Cell nucleus symmetry
- **Fractal Dimension**: "Coastline approximation" - 1

## Project Structure

```
UCI_Breast_Cancer/
├── README.md                    # Project documentation
├── .gitignore                   # Git ignore rules
├── breast_cancer_env/           # Python virtual environment
├── download_dataset.py          # Dataset download script
├── breast_cancer_ml.py          # Machine learning analysis
├── create_database.py           # SQLite database creation
├── query_database.py            # Database query examples
├── breast_cancer.db             # SQLite database (ignored)
├── breast_cancer_features.csv   # Features data (ignored)
├── breast_cancer_targets.csv    # Target labels (ignored)
├── malignant_cases.csv          # Exported malignant cases (ignored)
├── benign_cases.csv             # Exported benign cases (ignored)
└── diagnosis_summary.csv        # Summary statistics (ignored)
```

## Setup and Installation

### 1. Environment Setup
```bash
# Create virtual environment
python3 -m venv breast_cancer_env

# Activate environment
source breast_cancer_env/bin/activate

# Install dependencies
pip install ucimlrepo pandas scikit-learn
```

### 2. Download Dataset
```bash
python download_dataset.py
```

### 3. Create Database
```bash
python create_database.py
```

## Usage

### Machine Learning Analysis
```bash
python breast_cancer_ml.py
```

**Results:**
- **Random Forest**: 97.37% accuracy
- **SVM**: 97.37% accuracy  
- **Logistic Regression**: 96.49% accuracy

### Database Queries
```bash
python query_database.py
```

### SQLite CLI Access
```bash
sqlite3 breast_cancer.db
```

**Example Queries:**
```sql
-- Count by diagnosis
SELECT diagnosis, COUNT(*) FROM breast_cancer_data GROUP BY diagnosis;

-- High-risk cases
SELECT id, diagnosis, radius1, area1 
FROM breast_cancer_data 
ORDER BY radius1 DESC LIMIT 10;

-- Statistical summary
SELECT diagnosis, AVG(radius1), AVG(area1), AVG(texture1) 
FROM breast_cancer_data GROUP BY diagnosis;
```

## Model Performance

| Model | Accuracy | Precision (B/M) | Recall (B/M) |
|-------|----------|----------------|--------------|
| Random Forest | 97.37% | 96% / 100% | 100% / 93% |
| SVM | 97.37% | 96% / 100% | 100% / 93% |
| Logistic Regression | 96.49% | 96% / 97% | 99% / 93% |

### Confusion Matrix Analysis
- **True Negatives**: 71-72 (correctly identified benign)
- **False Positives**: 0-1 (benign misclassified as malignant)
- **False Negatives**: 3 (malignant misclassified as benign)
- **True Positives**: 39 (correctly identified malignant)

## Key Findings

### Statistical Differences
- **Malignant cases**: Average radius 17.463, area 978.4
- **Benign cases**: Average radius 12.147, area 462.8
- **Texture difference**: Malignant (21.6) vs Benign (17.9)

### Most Important Features (Random Forest)
1. Feature 23 (worst concave points)
2. Feature 27 (worst symmetry)  
3. Feature 20 (SE concave points)
4. Feature 22 (worst area)
5. Feature 7 (mean concavity)

## Database Schema

```sql
CREATE TABLE breast_cancer_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    diagnosis TEXT NOT NULL,
    radius1 REAL, texture1 REAL, perimeter1 REAL, area1 REAL,
    -- ... (30 feature columns total)
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

## Files and Dependencies

### Python Dependencies
- `pandas`: Data manipulation
- `scikit-learn`: Machine learning
- `ucimlrepo`: UCI dataset access
- `sqlite3`: Database (built-in)

### Generated Files
- CSV files (features, targets, exports)
- SQLite database file
- Virtual environment

*Note: Data files are excluded from version control via `.gitignore`*

## Medical Context

This dataset supports research into:
- **Automated diagnosis** from medical imaging
- **Feature importance** in cancer detection
- **Machine learning** applications in healthcare
- **Clinical decision support** systems

**Disclaimer**: This is for educational/research purposes only. Not for clinical use.

## Citations

```
Wolberg, W., Mangasarian, O., Street, N., & Street, W. (1995). 
Breast Cancer Wisconsin (Diagnostic). UCI Machine Learning Repository. 
https://doi.org/10.24432/C5DW2B
```

## License

Dataset: UCI Machine Learning Repository License  
Code: Educational use