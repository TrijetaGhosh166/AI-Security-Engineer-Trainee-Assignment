import requests

import matplotlib.pyplot as plt

# Fetch data from the FastAPI endpoint
response = requests.get("http://127.0.0.1:8000/students")
# check if the request was successful
if response.status_code == 200:
    students = response.json()
    #print the list of students

    for s in students:
        print(f"Name: {s['name']}, Score: {s['score']}")
else:
    print(f"Api request failed,{response.status_code}")        
#calculate the average score of the students
total_score=0
for s in students:
    total_score = total_score+s['score']
average_score = total_score/len(students)
print(f"The average score of the students is: {average_score}")

#bar chart of the students' scores
plt.figure(figsize=(15,7))
names = [s['name'] for s in students]
scores = [s['score'] for s in students]
plt.bar(names, scores,width=0.5, color='green')  
plt.xlabel("Students")
plt.ylabel("Scores")
plt.title("Student Scores")
plt.tight_layout() 
plt.show()


