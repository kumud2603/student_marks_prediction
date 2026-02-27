STUDENT MARKS PREDICTION USING LINEAR REGRESSION

PROJECT DESCRIPTION

This project predicts student marks based on the number of hours studied using a Machine Learning algorithm called Linear Regression.

The program performs the following tasks:

Loads student data from a CSV file

Visualizes the dataset using a scatter plot

Trains a Linear Regression model

Evaluates model performance

Predicts scores based on user input

TECHNOLOGIES USED

Python 3.x

Pandas

NumPy

Matplotlib

Scikit-Learn

DATASET INFORMATION

File Name: student_scores.csv

The dataset contains two columns:

Hours -> Number of hours studied
Scores -> Percentage scored

INSTALLATION STEPS

Install Python (if not installed)

Install required libraries using:

pip install pandas numpy matplotlib scikit-learn

HOW TO RUN THE PROJECT

Make sure these files are in the same folder:

student_marks_prediction.py

student_scores.csv

Then run the following command:

python student_marks_prediction.py

MACHINE LEARNING MODEL

Algorithm Used: Linear Regression

Train-Test Split:

80% Training Data

20% Testing Data

Evaluation Metrics:

Mean Absolute Error (MAE)

R² Score

OUTPUT FEATURES

Scatter plot of Hours vs Scores

Regression Line visualization

Actual vs Predicted comparison

Model evaluation results

Custom score prediction

Example:

Enter study hours to predict marks: 5
Predicted Score for 5 hours = 49.25

MODEL EQUATION

Scores = m × Hours + c

Where:
m = slope (coefficient)
c = intercept

PROJECT STRUCTURE

student-marks-prediction/

student_marks_prediction.py
student_scores.csv
README.txt
