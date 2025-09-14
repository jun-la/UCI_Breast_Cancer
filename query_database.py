import sqlite3
import pandas as pd

def connect_to_database():
    """Connect to the SQLite database"""
    try:
        conn = sqlite3.connect('breast_cancer.db')
        return conn
    except sqlite3.Error as e:
        print(f"❌ Database connection error: {e}")
        return None

def run_sample_queries():
    """Run various SQL queries to demonstrate database usage"""
    
    conn = connect_to_database()
    if not conn:
        return
    
    print("Breast Cancer Database Query Examples")
    print("=" * 40)
    
    # Query 1: Basic statistics
    print("\n1. BASIC STATISTICS")
    print("-" * 20)
    query1 = """
    SELECT 
        diagnosis,
        COUNT(*) as count,
        ROUND(AVG(radius1), 3) as avg_radius,
        ROUND(AVG(area1), 3) as avg_area,
        ROUND(AVG(texture1), 3) as avg_texture
    FROM breast_cancer_data 
    GROUP BY diagnosis
    ORDER BY diagnosis
    """
    
    df1 = pd.read_sql_query(query1, conn)
    print(df1.to_string(index=False))
    
    # Query 2: High-risk cases (largest radius and area)
    print("\n2. TOP 5 HIGH-RISK CASES (Largest radius + area)")
    print("-" * 50)
    query2 = """
    SELECT 
        id,
        diagnosis,
        ROUND(radius1, 3) as radius,
        ROUND(area1, 1) as area,
        ROUND(perimeter1, 1) as perimeter
    FROM breast_cancer_data 
    ORDER BY (radius1 + area1/100) DESC
    LIMIT 5
    """
    
    df2 = pd.read_sql_query(query2, conn)
    print(df2.to_string(index=False))
    
    # Query 3: Compare malignant vs benign features
    print("\n3. MALIGNANT vs BENIGN COMPARISON")
    print("-" * 35)
    query3 = """
    SELECT 
        'Malignant' as type,
        COUNT(*) as cases,
        ROUND(AVG(radius1), 3) as avg_radius,
        ROUND(AVG(texture1), 3) as avg_texture,
        ROUND(AVG(smoothness1), 4) as avg_smoothness,
        ROUND(AVG(compactness1), 4) as avg_compactness
    FROM breast_cancer_data 
    WHERE diagnosis = 'M'
    
    UNION ALL
    
    SELECT 
        'Benign' as type,
        COUNT(*) as cases,
        ROUND(AVG(radius1), 3) as avg_radius,
        ROUND(AVG(texture1), 3) as avg_texture,
        ROUND(AVG(smoothness1), 4) as avg_smoothness,
        ROUND(AVG(compactness1), 4) as avg_compactness
    FROM breast_cancer_data 
    WHERE diagnosis = 'B'
    """
    
    df3 = pd.read_sql_query(query3, conn)
    print(df3.to_string(index=False))
    
    # Query 4: Cases with extreme values
    print("\n4. EXTREME VALUES (Top/Bottom 3 by radius)")
    print("-" * 40)
    query4 = """
    SELECT 
        'Largest' as category,
        id,
        diagnosis,
        ROUND(radius1, 3) as radius,
        ROUND(area1, 1) as area
    FROM breast_cancer_data 
    ORDER BY radius1 DESC
    LIMIT 3
    """
    
    df4 = pd.read_sql_query(query4, conn)
    print(df4.to_string(index=False))
    
    # Query 4b: Smallest values
    query4b = """
    SELECT 
        'Smallest' as category,
        id,
        diagnosis,
        ROUND(radius1, 3) as radius,
        ROUND(area1, 1) as area
    FROM breast_cancer_data 
    ORDER BY radius1 ASC
    LIMIT 3
    """
    
    df4b = pd.read_sql_query(query4b, conn)
    print(df4b.to_string(index=False))
    
    # Query 5: Feature correlations (texture vs smoothness)
    print("\n5. TEXTURE vs SMOOTHNESS ANALYSIS")
    print("-" * 35)
    query5 = """
    SELECT 
        diagnosis,
        CASE 
            WHEN texture1 < 15 THEN 'Low Texture'
            WHEN texture1 < 20 THEN 'Medium Texture'
            ELSE 'High Texture'
        END as texture_category,
        CASE 
            WHEN smoothness1 < 0.09 THEN 'Low Smoothness'
            WHEN smoothness1 < 0.11 THEN 'Medium Smoothness'
            ELSE 'High Smoothness'
        END as smoothness_category,
        COUNT(*) as count
    FROM breast_cancer_data 
    GROUP BY diagnosis, texture_category, smoothness_category
    HAVING count > 5
    ORDER BY diagnosis, count DESC
    """
    
    df5 = pd.read_sql_query(query5, conn)
    print(df5.to_string(index=False))
    
    conn.close()

def export_query_results():
    """Export query results to CSV files"""
    
    conn = connect_to_database()
    if not conn:
        return
    
    print("\n" + "=" * 40)
    print("EXPORTING QUERY RESULTS TO CSV")
    print("=" * 40)
    
    # Export malignant cases
    malignant_query = """
    SELECT * FROM breast_cancer_data 
    WHERE diagnosis = 'M'
    ORDER BY radius1 DESC
    """
    
    df_malignant = pd.read_sql_query(malignant_query, conn)
    df_malignant.to_csv('malignant_cases.csv', index=False)
    print(f"✓ Exported {len(df_malignant)} malignant cases to 'malignant_cases.csv'")
    
    # Export benign cases
    benign_query = """
    SELECT * FROM breast_cancer_data 
    WHERE diagnosis = 'B'
    ORDER BY radius1 DESC
    """
    
    df_benign = pd.read_sql_query(benign_query, conn)
    df_benign.to_csv('benign_cases.csv', index=False)
    print(f"✓ Exported {len(df_benign)} benign cases to 'benign_cases.csv'")
    
    # Export summary statistics
    summary_query = """
    SELECT 
        diagnosis,
        COUNT(*) as total_cases,
        ROUND(AVG(radius1), 3) as avg_radius,
        ROUND(MIN(radius1), 3) as min_radius,
        ROUND(MAX(radius1), 3) as max_radius,
        ROUND(AVG(area1), 1) as avg_area,
        ROUND(AVG(texture1), 3) as avg_texture,
        ROUND(AVG(smoothness1), 4) as avg_smoothness
    FROM breast_cancer_data 
    GROUP BY diagnosis
    """
    
    df_summary = pd.read_sql_query(summary_query, conn)
    df_summary.to_csv('diagnosis_summary.csv', index=False)
    print(f"✓ Exported diagnosis summary to 'diagnosis_summary.csv'")
    
    conn.close()

def interactive_query():
    """Allow user to run custom SQL queries"""
    
    conn = connect_to_database()
    if not conn:
        return
    
    print("\n" + "=" * 40)
    print("INTERACTIVE QUERY MODE")
    print("=" * 40)
    print("Available table: breast_cancer_data")
    print("Available columns: diagnosis, radius1-3, texture1-3, area1-3, etc.")
    print("Type 'quit' to exit")
    
    while True:
        try:
            query = input("\nEnter SQL query: ").strip()
            
            if query.lower() == 'quit':
                break
            
            if not query:
                continue
            
            # Simple validation to prevent harmful queries
            if any(keyword in query.upper() for keyword in ['DROP', 'DELETE', 'UPDATE', 'INSERT']):
                print("❌ Only SELECT queries are allowed")
                continue
            
            df = pd.read_sql_query(query, conn)
            print(f"\nResult ({len(df)} rows):")
            print(df.to_string(index=False))
            
        except Exception as e:
            print(f"❌ Query error: {e}")
    
    conn.close()

def main():
    """Main function to demonstrate database queries"""
    
    # Run sample queries
    run_sample_queries()
    
    # Export results
    export_query_results()
    
    # Interactive mode (commented out for script execution)
    # interactive_query()

if __name__ == "__main__":
    main()