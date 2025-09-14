from ucimlrepo import fetch_ucirepo 
  
# fetch dataset 
breast_cancer_wisconsin_diagnostic = fetch_ucirepo(id=17) 
  
# data (as pandas dataframes) 
X = breast_cancer_wisconsin_diagnostic.data.features 
y = breast_cancer_wisconsin_diagnostic.data.targets 
  
# metadata 
print(breast_cancer_wisconsin_diagnostic.metadata) 
  
# variable information 
print(breast_cancer_wisconsin_diagnostic.variables)

# Save the data to CSV files
X.to_csv('breast_cancer_features.csv', index=False)
y.to_csv('breast_cancer_targets.csv', index=False)

print(f"\nDataset downloaded successfully!")
print(f"Features shape: {X.shape}")
print(f"Targets shape: {y.shape}")
print(f"Files saved: breast_cancer_features.csv, breast_cancer_targets.csv")