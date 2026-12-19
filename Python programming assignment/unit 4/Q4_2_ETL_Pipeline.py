import csv
import json
import xml.etree.ElementTree as ET
from statistics import mean

# Sample student data
students = [
    [101, "Aman", "CSE", 85, "Pass"],
    [102, "Riya", "IT", 92, "Pass"],
    [103, "Rahul", "CSE", 65, "Pass"],
    [104, "Priya", "ECE", 78, "Pass"],
    [105, "Karan", "IT", 55, "Fail"],
    [106, "Neha", "CSE", 88, "Pass"],
    [107, "Arjun", "ECE", 72, "Pass"],
    [108, "Simran", "IT", 95, "Pass"],
    [109, "Ankit", "ECE", 60, "Fail"],
    [110, "Meera", "CSE", 90, "Pass"]
]

# Create CSV file
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
    writer.writerows(students)

# Read CSV file
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    records = list(reader)

# Calculate statistics group-wise
groups = {}

for student in records:
    branch = student["Branch"]
    score = float(student["Score"])

    if branch not in groups:
        groups[branch] = []

    groups[branch].append(score)

print("Branch-wise Statistics")

for branch, scores in groups.items():
    print(branch)
    print("Mean:", mean(scores))
    print("Minimum:", min(scores))
    print("Maximum:", max(scores))
    print("Count:", len(scores))

# Filter students scoring 70 or more
filtered = [
    student for student in records
    if float(student["Score"]) >= 70
]

# Export JSON
with open("students.json", "w") as file:
    json.dump(filtered, file, indent=4)

# Export XML
root = ET.Element("Students")

for student in filtered:
    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():
        ET.SubElement(student_element, key).text = str(value)

tree = ET.ElementTree(root)
ET.indent(tree, space="    ")
tree.write("students.xml", encoding="unicode")

# Export HTML
html = """
<html>
<head>
<title>Student Report</title>
<style>
table {
    border-collapse: collapse;
    width: 70%;
}
th, td {
    border: 1px solid black;
    padding: 10px;
    text-align: center;
}
th {
    background-color: lightblue;
}
</style>
</head>
<body>
<h2>Student Performance Report</h2>
<table>
<tr>
<th>ID</th>
<th>Name</th>
<th>Branch</th>
<th>Score</th>
<th>Status</th>
</tr>
"""

for student in filtered:
    html += "<tr>"
    for value in student.values():
        html += f"<td>{value}</td>"
    html += "</tr>"

html += """
</table>
</body>
</html>
"""

with open("students.html", "w") as file:
    file.write(html)

print("\nETL Pipeline Completed Successfully!")
print("CSV, JSON, XML and HTML files created.")
print("Students scoring 70 or above:", len(filtered))