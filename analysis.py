import pandas as pd

df = pd.read_csv("student_data.csv")

print("Student Data")
print(df)

print("\nAverage Marks")
print(df[["Math","Science","English"]].mean())

print("\nTop Performer")
df["Total"] = df["Math"] + df["Science"] + df["English"]
print(df.loc[df["Total"].idxmax()])