import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("employees.csv")

## Bar chart of average salary per department with title, axis labels and values on the bars
avg_salary = df.groupby("department")["salary"].mean()
bars = plt.bar(avg_salary.index, avg_salary.values)
plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.bar_label(bars, fmt="%.0f")
plt.savefig("avg_salary_bar.png")
plt.show()

## Histogram of salaries with 5 bins
plt.hist(df["salary"], bins=5, color="lightgreen", edgecolor="black")

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")

plt.tight_layout()
plt.savefig("2_salary_histogram.png")
plt.show()

## Scatter plot of id vs salary coloured by department with a legend
for dept, group in df.groupby("department"):
    plt.scatter(group["id"], group["salary"], label=dept, s=60, alpha=0.8)

plt.title("Employee ID vs Salary by Department")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend(title="Department")
plt.grid(True, linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("3_id_vs_salary_scatter.png")
plt.show()
plt.close()



## Line Chart: Monthly Sales (Jan to Jun)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.plot(months, sales, marker="o")

plt.title("Monthly Sales (Jan - Jun)")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.savefig("monthly_sales.png")
plt.show()
