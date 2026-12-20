import pandas as pd
import sqlite3


#read csv file and print
read_csv =pd.read_csv("employee.csv")
print(read_csv)

#storedata csv to database
database_values=sqlite3.connect("employee.db")
read_csv.to_sql('employee', database_values, if_exists='replace', index=False)
Query="""
        SELECT name AS NAME, email AS EMAIL FROM employee
"""
print("Data from database")
row=database_values.execute(Query)
for r in row:
    print(r)
