import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import pandas as pd
import plotly.express as px

# Load your downloaded dataset
df = pd.read_csv('StudentsPerformance.csv')

# Initialize Dash app
app = dash.Dash(__name__)
app.title = "Student Record System"

# Layout
app.layout = html.Div([
    html.H1("Student Record Dashboard", style={'textAlign': 'center', 'color':'#1f77b4'}),
    
    html.Br(),
    html.H2("Select a Student:", style={'color':'#ff7f0e'}),
    dcc.Dropdown(
        id='student-dropdown',
        options=[{'label': f"Student {i}", 'value': i} for i in df.index],
        value=0,
        clearable=False
    ),
    
    html.Br(),
    html.H2("Student Marks Comparison"),
    dcc.Graph(id='marks-graph'),
    
    html.Br(),
    html.H2("Attendance Analysis"),
    dcc.Graph(id='attendance-graph')
])

# Callback to update graphs
@app.callback(
    Output('marks-graph', 'figure'),
    Output('attendance-graph', 'figure'),
    Input('student-dropdown', 'value')
)
def update_dashboard(selected_index):
    student_data = df.iloc[[selected_index]]
    student_label = f"Student {selected_index + 1}"
    
    math = student_data['math score'].values[0]
    reading = student_data['reading score'].values[0]
    writing = student_data['writing score'].values[0]
    
    # Marks chart
    marks_fig = px.bar(
        x=['Math', 'Reading', 'Writing'],
        y=[math, reading, writing],
        labels={'x':'Subject', 'y':'Marks'},
        title=f"Marks of {student_label}"
    )
    
    # Attendance (if dataset has 'attendance' column)
    attendance_value = student_data['attendance'].values[0] if 'attendance' in df.columns else 100
    attendance_fig = px.pie(
        names=['Attended', 'Missed'],
        values=[attendance_value, 100-attendance_value],
        title=f"Attendance of {student_label}"
    )
    
    return marks_fig, attendance_fig

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
