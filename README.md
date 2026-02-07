🎓 Student Record System Dashboard


📌 Project Overview

The Student Record System Dashboard is an interactive web application built with Python Dash, Plotly, and Pandas. It allows users to analyze student academic performance in real-time using the Kaggle Students Performance dataset.

Educators, students, and data enthusiasts can easily visualize subject-wise scores, check student details, and gain insights from interactive charts.

✨ Features

🖱 Interactive Dropdown: Select any student to view individual performance.

📊 Marks Visualization: Bar chart for Math, Reading, and Writing scores.

📝 Student Details: Gender, ethnicity, parental education, lunch type, and test preparation course.

⚡ Real-time Dashboard: Charts and details update instantly based on the selected student.

💻 Easy Setup: Lightweight dashboard running locally in your browser.

📁 Dataset

Source: Kaggle – Students Performance in Exams

File: StudentsPerformance.csv

Columns:

1)gender

2)race/ethnicity

3)parental level of education

4)lunch

5)test preparation course

6)math score

7)reading score

8)writing score

⚠ Make sure the dataset CSV file is in the project root folder before running the dashboard.

🛠 Tech Stack

Python 3.7+

Dash – for interactive web dashboards

Plotly – for dynamic visualizations

Pandas – for data manipulation

💻 Installation and Setup

Clone the repository:

git clone https://github.com/yourusername/student-record-dashboard.git
cd student-record-dashboard


Create a virtual environment (recommended):

python -m venv venv
# Activate venv:
# Windows
.\venv\Scripts\activate
# Mac/Linux
source venv/bin/activate


Install dependencies:

pip install dash pandas plotly


Place the dataset (StudentsPerformance.csv) in the project folder.

Run the dashboard:

python app.py


Open your browser and navigate to:

http://127.0.0.1:8050/

📷 Screenshots


<img width="1920" height="1020" alt="Screenshot 2026-02-07 205803" src="https://github.com/user-attachments/assets/384fc58b-b4ff-42bc-80d7-ebc361340f49" />
<img width="1920" height="1020" alt="Screenshot 2026-02-07 205826" src="https://github.com/user-attachments/assets/a1f80592-a3c4-4a54-97e6-584c33f90f35" />

<img width="1920" height="1020" alt="Screenshot 2026-02-07 205938" src="https://github.com/user-attachments/assets/7b27c4f5-d00b-4e82-9330-ec43339005f5" />

<img width="1920" height="1020" alt="Screenshot 2026-02-07 205943" src="https://github.com/user-attachments/assets/577ebd94-382b-4e5f-96d2-a7cd7412b1d7" />


<img width="1920" height="1020" alt="Screenshot 2026-02-07 210231" src="https://github.com/user-attachments/assets/8ba56830-70d4-4269-8f5a-526c4bcde2e5" />



Dashboard Overview:


Student Performance Chart:


📝 Usage

Open the dashboard in your browser.

Use the dropdown menu to select a student.

View the bar chart for Math, Reading, and Writing scores.

Check the student details below the chart.

Analyze trends or patterns across students (future upgrade can include all-student comparison charts).

🚀 Future Enhancements

Add all students marks comparison chart.

Highlight top performers with color codes.

Add filters for gender, ethnicity, parental education, or test preparation course.

Integrate predictive analytics to estimate future performance.

Deploy the dashboard online using Heroku, Streamlit Cloud, or Dash Enterprise.

🤝 Contributing

Contributions are welcome!

Fork the repository

Create a feature branch (git checkout -b feature-name)

Commit your changes (git commit -m 'Add feature')

Push to the branch (git push origin feature-name)

Open a Pull Request
