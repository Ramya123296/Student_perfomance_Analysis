# STUDENT PERFORMANCE ANALYSIS PROJECT

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load Dataset
df = pd.read_csv("Student_analysis.csv")

print("STUDENT PERFORMANCE ANALYSIS")
print("--------------------------------")

# 2. First 5 Records
print("\nFirst 5 Records:")
print(df.head())

# 3. Dataset Information
print("\nDataset Information:")
df.info()

# 4. Statistical Summary
print("\nStatistical Summary:")
print(df.describe())

# 5. Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# 6. Average Final Exam Score
print("\nAverage Final Exam Score:")
print(df["FinalExamScore"].mean())

# 7. Study Hours vs Final Score
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="StudyHoursPerDay",
    y="FinalExamScore",
    hue="Gender",
    s=100
)
plt.title("Study Hours vs Final Exam Score")
plt.grid(True)
plt.tight_layout()
plt.show()

# 8. Attendance vs Final Score
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="AttendancePercentage",
    y="FinalExamScore",
    hue="Gender",
    s=100
)
plt.title("Attendance vs Final Exam Score")
plt.grid(True)
plt.tight_layout()
plt.show()

# 9. Gender-wise Performance
gender_scores = df.groupby("Gender")["FinalExamScore"].mean()

print("\nAverage Final Exam Score by Gender:")
print(gender_scores)

gender_scores.plot(kind="bar", figsize=(7, 5))
plt.title("Gender-wise Average Final Exam Score")
plt.xlabel("Gender")
plt.ylabel("Average Final Exam Score")
plt.tight_layout()
plt.show()

# 10. Correlation Analysis
numeric_cols = [
    "Age",
    "StudyHoursPerDay",
    "AttendancePercentage",
    "PreviousExamScore",
    "SleepHours",
    "FinalExamScore"
]

correlation = df[numeric_cols].corr()

plt.figure(figsize=(10, 7))
sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)
plt.title("Student Performance Correlation Heatmap")
plt.tight_layout()
plt.show()

# 11. Factors Affecting Final Exam Score
correlation_with_final = correlation["FinalExamScore"].sort_values(
    ascending=False
)

print("\nFactors Related to Final Exam Score:")
print(correlation_with_final)

correlation_with_final.drop(
    "FinalExamScore"
).sort_values().plot(kind="barh", figsize=(8, 5))

plt.title("Factors Related to Final Exam Score")
plt.xlabel("Correlation")
plt.tight_layout()
plt.show()

# 12. Project Conclusion
print("\nPROJECT CONCLUSION")
print("-------------------")
print("Average Final Exam Score:", df["FinalExamScore"].mean())
print("Student Performance Analysis Completed Successfully!")
