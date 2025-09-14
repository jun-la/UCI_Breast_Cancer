import sqlite3
import pandas as pd
import os

def create_database():
    """Create SQLite database and tables for breast cancer data"""
    
    # Create database connection
    conn = sqlite3.connect('breast_cancer.db')
    cursor = conn.cursor()
    
    # Drop tables if they exist (for fresh start)
    cursor.execute('DROP TABLE IF EXISTS breast_cancer_data')
    
    # Create main table with all features and diagnosis
    create_table_sql = """
    CREATE TABLE breast_cancer_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        diagnosis TEXT NOT NULL,
        
        -- Mean features (1-10)
        radius1 REAL,
        texture1 REAL,
        perimeter1 REAL,
        area1 REAL,
        smoothness1 REAL,
        compactness1 REAL,
        concavity1 REAL,
        concave_points1 REAL,
        symmetry1 REAL,
        fractal_dimension1 REAL,
        
        -- Standard error features (11-20)
        radius2 REAL,
        texture2 REAL,
        perimeter2 REAL,
        area2 REAL,
        smoothness2 REAL,
        compactness2 REAL,
        concavity2 REAL,
        concave_points2 REAL,
        symmetry2 REAL,
        fractal_dimension2 REAL,
        
        -- Worst features (21-30)
        radius3 REAL,
        texture3 REAL,
        perimeter3 REAL,
        area3 REAL,
        smoothness3 REAL,
        compactness3 REAL,
        concavity3 REAL,
        concave_points3 REAL,
        symmetry3 REAL,
        fractal_dimension3 REAL,
        
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """
    
    cursor.execute(create_table_sql)
    print("✓ Created breast_cancer_data table")
    
    # Create index for faster queries
    cursor.execute('CREATE INDEX idx_diagnosis ON breast_cancer_data(diagnosis)')
    print("✓ Created index on diagnosis column")
    
    conn.commit()
    conn.close()
    print("✓ Database created successfully: breast_cancer.db")

def load_data_to_database():
    """Load CSV data into SQLite database"""
    
    # Check if CSV files exist
    if not os.path.exists('breast_cancer_features.csv'):
        print("❌ breast_cancer_features.csv not found!")
        return
    
    if not os.path.exists('breast_cancer_targets.csv'):
        print("❌ breast_cancer_targets.csv not found!")
        return
    
    # Load CSV data
    print("Loading CSV data...")
    features = pd.read_csv('breast_cancer_features.csv')
    targets = pd.read_csv('breast_cancer_targets.csv')
    
    print(f"Features shape: {features.shape}")
    print(f"Targets shape: {targets.shape}")
    
    # Combine features and targets
    combined_data = pd.concat([targets, features], axis=1)
    print(f"Combined data shape: {combined_data.shape}")
    
    # Connect to database
    conn = sqlite3.connect('breast_cancer.db')
    
    # Insert data into database
    print("Inserting data into database...")
    combined_data.to_sql('breast_cancer_data', conn, if_exists='append', index=False)
    
    # Verify insertion
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) FROM breast_cancer_data')
    count = cursor.fetchone()[0]
    print(f"✓ Inserted {count} records into database")
    
    # Show sample data
    cursor.execute('SELECT * FROM breast_cancer_data LIMIT 3')
    sample_data = cursor.fetchall()
    print("\nSample records:")
    for i, row in enumerate(sample_data, 1):
        print(f"Record {i}: ID={row[0]}, Diagnosis={row[1]}, Radius1={row[2]:.3f}")
    
    conn.close()

def verify_database():
    """Verify the database content and show statistics"""
    
    if not os.path.exists('breast_cancer.db'):
        print("❌ Database file not found!")
        return
    
    conn = sqlite3.connect('breast_cancer.db')
    cursor = conn.cursor()
    
    print("\n" + "="*50)
    print("DATABASE VERIFICATION")
    print("="*50)
    
    # Total records
    cursor.execute('SELECT COUNT(*) FROM breast_cancer_data')
    total_count = cursor.fetchone()[0]
    print(f"Total records: {total_count}")
    
    # Diagnosis distribution
    cursor.execute('SELECT diagnosis, COUNT(*) FROM breast_cancer_data GROUP BY diagnosis')
    diagnosis_counts = cursor.fetchall()
    print("\nDiagnosis distribution:")
    for diagnosis, count in diagnosis_counts:
        print(f"  {diagnosis}: {count}")
    
    # Feature statistics for radius1
    cursor.execute('''
        SELECT 
            AVG(radius1) as avg_radius,
            MIN(radius1) as min_radius,
            MAX(radius1) as max_radius
        FROM breast_cancer_data
    ''')
    radius_stats = cursor.fetchone()
    print(f"\nRadius1 statistics:")
    print(f"  Average: {radius_stats[0]:.3f}")
    print(f"  Minimum: {radius_stats[1]:.3f}")
    print(f"  Maximum: {radius_stats[2]:.3f}")
    
    # Show table schema
    cursor.execute("PRAGMA table_info(breast_cancer_data)")
    columns = cursor.fetchall()
    print(f"\nTable schema ({len(columns)} columns):")
    for col in columns[:5]:  # Show first 5 columns
        print(f"  {col[1]} ({col[2]})")
    print("  ... (and more)")
    
    conn.close()

def main():
    """Main function to create database and load data"""
    print("Breast Cancer Database Creation")
    print("=" * 35)
    
    # Step 1: Create database and tables
    create_database()
    
    # Step 2: Load data from CSV files
    load_data_to_database()
    
    # Step 3: Verify the database
    verify_database()
    
    print(f"\n✅ Database setup complete!")
    print(f"Database file: breast_cancer.db")
    print(f"You can now query the data using SQL!")

if __name__ == "__main__":
    main()