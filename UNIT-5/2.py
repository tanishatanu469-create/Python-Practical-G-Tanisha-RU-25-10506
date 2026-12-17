'''Using a Pandas DataFrame of 20+ students across 5 subjects, compute subject averages, total scores, and 
grade categories ( A/B/C/D/F ). Generate and save three styled Matplotlib charts: (a) a grouped/colored Bar 
Chart comparing average marks per subject with value labels, (b) a Pie Chart displaying percentage grade 
distribution with exploded top slice, and (c) a Histogram showing the distribution of overall percentages. 
Include legends, grids, titles, and save each as a high-DPI .png .'''


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# -----------------------------------------
# 1. Create student marks dataset
# -----------------------------------------

np.random.seed(42)

students = [
    "Aarav", "Ananya", "Rahul", "Priya", "Rohan",
    "Sneha", "Amit", "Neha", "Karan", "Pooja",
    "Arjun", "Simran", "Vikash", "Kavya", "Aditya",
    "Isha", "Varun", "Meera", "Riya", "Sahil",
    "Nisha", "Rohit", "Tanvi", "Manish", "Diya"
]

data = {
    "Student": students,
    "Python": np.random.randint(45, 101, 25),
    "Java": np.random.randint(45, 101, 25),
    "DBMS": np.random.randint(45, 101, 25),
    "Mathematics": np.random.randint(45, 101, 25),
    "Statistics": np.random.randint(45, 101, 25)
}

df = pd.DataFrame(data)

subjects = [
    "Python", "Java", "DBMS",
    "Mathematics", "Statistics"
]

# -----------------------------------------
# 2. Calculate total marks and percentage
# -----------------------------------------

df["Total"] = df[subjects].sum(axis=1)

df["Percentage"] = df["Total"] / 5

# -----------------------------------------
# 3. Assign grades
# -----------------------------------------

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

print("STUDENT PERFORMANCE DATA:")
print(df.to_string(index=False))


# -----------------------------------------
# 4. Calculate subject averages
# -----------------------------------------

subject_average = df[subjects].mean()

print("\nAVERAGE MARKS PER SUBJECT:")
print(subject_average)

print("\nCLASS PERFORMANCE SUMMARY:")
print("Average Total Marks:", df["Total"].mean())
print("Average Percentage:", df["Percentage"].mean())


# -----------------------------------------
# 5. Calculate grade distribution
# -----------------------------------------

grade_order = ["A", "B", "C", "D", "F"]

grade_count = (
    df["Grade"]
    .value_counts()
    .reindex(grade_order, fill_value=0)
)

grade_percentage = (grade_count / len(df)) * 100

print("\nGRADE DISTRIBUTION:")
print(grade_count)

print("\nGRADE DISTRIBUTION IN PERCENTAGE:")
print(grade_percentage.round(2))


# -----------------------------------------
# 6. BAR CHART - Subject-wise averages
# -----------------------------------------

colors = [
    "skyblue", "orange", "lightgreen",
    "salmon", "plum"
]

plt.figure(figsize=(10, 6))

bars = plt.bar(
    subjects,
    subject_average.values,
    color=colors,
    edgecolor="black"
)

# Add value labels above bars
for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 1,
        f"{height:.2f}",
        ha="center",
        fontsize=10,
        fontweight="bold"
    )

# Create legend
legend_items = [
    Patch(facecolor=colors[i], label=subjects[i])
    for i in range(len(subjects))
]

plt.legend(handles=legend_items, title="Subjects")

plt.title("Average Marks Comparison by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.savefig("subject_average_bar.png", dpi=300)
plt.show()


# -----------------------------------------
# 7. PIE CHART - Grade distribution
# -----------------------------------------

plt.figure(figsize=(8, 8))

pie_colors = [
    "green", "skyblue", "orange", "gold", "red"
]

# Explode the largest grade category
largest_index = np.argmax(grade_count.values)

explode = [0] * len(grade_order)
explode[largest_index] = 0.15

plt.pie(
    grade_count.values,
    labels=grade_order,
    autopct="%1.1f%%",
    startangle=90,
    explode=explode,
    colors=pie_colors,
    shadow=True
)

plt.title("Percentage Distribution of Student Grades")
plt.legend(
    grade_order,
    title="Grades",
    loc="best"
)

plt.tight_layout()

plt.savefig("grade_distribution_pie.png", dpi=300)
plt.show()


# -----------------------------------------
# 8. HISTOGRAM - Overall percentages
# -----------------------------------------

plt.figure(figsize=(10, 6))

plt.hist(
    df["Percentage"],
    bins=8,
    color="cornflowerblue",
    edgecolor="black",
    alpha=0.85,
    label="Students"
)

plt.title("Distribution of Overall Student Percentages")
plt.xlabel("Overall Percentage")
plt.ylabel("Number of Students")

plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.savefig("percentage_histogram.png", dpi=300)
plt.show()


# -----------------------------------------
# 9. Final results
# -----------------------------------------

print("\nFINAL SUMMARY")
print("---------------------------")
print("Total Students:", len(df))
print("Number of Subjects:", len(subjects))
print("Class Average:", round(df["Percentage"].mean(), 2), "%")
print("Highest Percentage:", df["Percentage"].max(), "%")
print("Lowest Percentage:", df["Percentage"].min(), "%")

print("\nCHARTS SAVED SUCCESSFULLY:")
print("1. subject_average_bar.png")
print("2. grade_distribution_pie.png")
print("3. percentage_histogram.png")

print("\nStudent Performance Analysis Completed!")
