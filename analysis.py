import pandas as pd

df = pd.read_csv("student_data.csv")

print("Student Data")
print(df)

# Subjects column
subjects = ["Math","Science","English"]

# Calculate Total Marks
df["Total"] = df[subjects].sum(axis=1)

# Calculate Percentage
df["Percentage"] = (df["Total"] / 300) * 100

# Grade Assignment
def grade(percent):
    if percent >= 90:
        return "A+"
    elif percent >= 80:
        return "A"
    elif percent >= 70:
        return "B"
    elif percent >= 60:
        return "C"
    else:
        return "D"

df["Grade"] = df["Percentage"].apply(grade)


print("\nAverage Marks")
print(df[subjects].mean())

print("\nTop Performer")
print(df.loc[df["Total"].idxmax()])

# Save Report
df.to_csv("student_report.csv", index=False)

print("\nStudent report saved successfully!")