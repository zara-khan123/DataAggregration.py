import pandas as pd 

data = pd.DataFrame({
	'Employee' : [
	'Jack', 'John', 'Bill', 'Ali', 'Gafoor', 'Bilal', 'Ahmed', 'Shoaib',
	'Omair', 'Zubair', 'Abdul', 'Rahman', 'Raheem', 'David', 'Kabir', 'Sana',
	'Fatima', 'Irfan', 'Imran', 'Zaid', 'Amaya', 'Farhan', 'Faizan', 'Noor', 
	'Sofia', 'Sara', 'Iqra', 'Adeebah', 'Zoha', 'Zainab', 'Zara', 'Asiya'
	],

	'Department': [
	'HR', 'Finance', 'HR', 'Finance', 'HR', 'IT', 'IT', 'Finance', 
	'HR', 'IT' ,'Finance', 'HR', 'IT', 'HR', 'Finance', 'IT',  
	'Finance', 'IT', 'HR', 'Finance', 'IT', 'HR', 'Finance', 'IT', 
	'HR', 'Finance', 'IT', 'HR', 'Finance', 'HR', 'Finance', 'IT'
	],

	'Salary': [
     50000, 70000, 60000, 80000, 55000,75000, 72000, 68000,
     62000, 76000, 59000, 83000, 74000, 61000, 79000,78000,
     65000, 75000, 74000, 63000, 80000, 71000, 64000, 82000, 
     75000, 68000, 83000,79000, 70000, 88000, 76000, 12000
    ],

     'Experience': [
      2,5,3,6,2,4,5,4,
      7,3,5,2,8,4,3,6,
      7,4,3,5,4,2,6,5,
      4,2,8,5,3,6,5,4
     ]

     })

department_summary = data.groupby('Department').agg({
	'Salary' : ['mean', 'min', 'max', 'sum'],
	'Experience': ['mean', 'min', 'max'],
    'Employee': 'count'

	})

print("Department-wise Aggregation:\n")
print(department_summary)

# Aggregate data by Department and Experience level
experience_summary = data.groupby(['Department', 'Experience']).agg({
  'Salary': ['mean', 'count']
})

print("\nDepartment & Experience-wise Aggregation:\n")
print(experience_summary)

# Overall aggregation
overall_summary = data.agg({
'Salary': ['mean', 'min', 'max', 'sum'],
 'Experience': ['mean', 'min', 'max']
})

print("\nOverall Company Aggregation:\n")
print(overall_summary)