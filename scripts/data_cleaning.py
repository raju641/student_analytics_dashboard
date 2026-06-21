import pandas as pd

# 1. Data Load 
try:
    df = pd.read_csv('data/StudentsPerformance.csv')
except FileNotFoundError:
    df = pd.read_csv('C:/Users/raju9/OneDrive/Desktop/student_analytics_dashboard/data/StudentsPerformance.csv')


print("✅ Dataset successfully loaded")

# 2. Basic Metrics Check
print("--- Dataset Overview (First 5 Rows) ---")
print(df.head())

print("\n--- Subject Averages ---")
print(f"Average Math Score: {df['math score'].mean():.2f}")
print(f"Average Reading Score: {df['reading score'].mean():.2f}")
print(f"Average Writing Score: {df['writing score'].mean():.2f}")

# 3. New Columns for Dashboard (Total + Percentage)
df['total_score'] = df['math score'] + df['reading score'] + df['writing score']
df['percentage'] = df['total_score'] / 3

# 4. Save Cleaned Data
df.to_csv('data/cleaned_students.csv', index=False)
print("\n💾 Cleaned data save ho gaya")
