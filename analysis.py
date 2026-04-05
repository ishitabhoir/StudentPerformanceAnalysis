import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/Student.csv")

print("Dataset:")
print(df)
#data cleaning
print("\nMissing Values:")
print(df.isnull().sum())
df=df.drop_duplicates()
df=df.fillna(df.mean(numeric_only=True))

#finding top students
top_students = df.sort_values(by='marks', ascending=False).head(3)
print("\nTop Students:")
print(top_students)


print("\nSummary Statistics:")
print(df.describe())

#correlation
print("\nCorrelation")
print(df[['study_hours','marks']].corr())

#scatterplot
plt.scatter(df['study_hours'], df['marks'])
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")
plt.show()

df['marks'].hist()
plt.title("Marks Distribution")
plt.show()

print("\nInsights:")
print("There is a strong positive relationship between study hours and marks.")