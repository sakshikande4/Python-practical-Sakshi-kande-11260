import pandas as pd
import matplotlib.pyplot as plt

# Create student dataset
data = {
    "Name": [
        "Aman", "Riya", "Rahul", "Priya", "Karan",
        "Neha", "Arjun", "Simran", "Ankit", "Meera",
        "Rohan", "Sneha", "Vikas", "Pooja", "Varun",
        "Isha", "Aditya", "Kavya", "Manish", "Tanya"
    ],
    "Python": [
        85, 90, 65, 78, 55, 88, 72, 95, 60, 90,
        82, 76, 68, 92, 74, 89, 80, 84, 62, 96
    ],
    "Java": [
        80, 85, 70, 75, 50, 90, 68, 92, 55, 88,
        78, 82, 65, 95, 72, 86, 84, 79, 60, 91
    ],
    "Maths": [
        75, 92, 60, 80, 45, 85, 70, 98, 58, 90,
        76, 88, 62, 94, 78, 82, 86, 80, 55, 95
    ],
    "DSA": [
        88, 95, 72, 82, 58, 90, 75, 96, 62, 85,
        80, 78, 70, 92, 76, 88, 84, 86, 65, 94
    ],
    "English": [
        90, 88, 75, 85, 65, 92, 80, 95, 70, 87,
        82, 85, 72, 90, 78, 94, 86, 89, 68, 96
    ]
}

df = pd.DataFrame(data)

# Calculate total and percentage
subjects = ["Python", "Java", "Maths", "DSA", "English"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Assign grades
def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

print("Student Performance:")
print(df)

# Calculate subject averages
averages = df[subjects].mean()

print("\nSubject Averages:")
print(averages)

# Grade distribution
grade_count = df["Grade"].value_counts()

# Chart 1: Bar Chart
plt.figure(figsize=(8, 5))

bars = plt.bar(
    averages.index,
    averages.values,
    label="Average Marks"
)

plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.legend()
plt.grid(axis="y")

plt.savefig("bar_chart.png", dpi=300)
plt.show()

# Chart 2: Pie Chart
plt.figure(figsize=(7, 7))

plt.pie(
    grade_count.values,
    labels=grade_count.index,
    autopct="%1.1f%%",
    explode=[0.1 if i == 0 else 0 for i in range(len(grade_count))],
    startangle=90
)

plt.title("Grade Distribution")
plt.legend(title="Grades")

plt.savefig("pie_chart.png", dpi=300)
plt.show()

# Chart 3: Histogram
plt.figure(figsize=(8, 5))

plt.hist(
    df["Percentage"],
    bins=5,
    edgecolor="black",
    label="Student Percentages"
)

plt.title("Distribution of Student Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y")

plt.savefig("histogram.png", dpi=300)
plt.show()

print("\nAll Three Charts Saved Successfully!")