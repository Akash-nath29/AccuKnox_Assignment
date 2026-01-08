import requests
import numpy as np
import matplotlib.pyplot as plt

student_data = requests.get("http://localhost:8000/student_scores").json()

# print(student_data)

student_names = np.array([])
student_scores = np.array([])

for student in student_data:
    # print(student)
    student_names = np.append(student_names, student['name'])
    student_scores = np.append(student_scores, student['score'])
    
# print(student_names)

avg_score = np.mean(student_scores)
print(f"Average Score: {avg_score}")

plt.bar(student_names, student_scores, color='red')
plt.xlabel('Student Names')
plt.ylabel('Scores')
plt.title('Student Test Scores')
plt.legend()
plt.tight_layout()
plt.show()