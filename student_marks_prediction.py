# ==========================================
# 🎓 Student Marks Prediction using Linear Regression
# ==========================================

# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Step 1: Load the dataset
try:
    data = pd.read_csv("student_scores.csv")
    print("✅ Dataset loaded successfully!\n")
except FileNotFoundError:
    print("❌ Error: student_scores.csv file not found!")
    exit()

print(data.head())

# Step 2: Visualize the data
plt.figure(figsize=(6,4))
plt.scatter(data['Hours'], data['Scores'])
plt.title("Hours vs Scores")
plt.xlabel("Hours Studied")
plt.ylabel("Percentage Score")
plt.show()

# Step 3: Prepare the data
X = data[['Hours']]
y = data['Scores']

# Step 4: Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Step 5: Train Model
model = LinearRegression()
model.fit(X_train, y_train)

print("\n🎯 Model trained successfully!")

# Print Model Equation
print("\n📌 Model Equation:")
print(f"Scores = {model.coef_[0]:.2f} * Hours + {model.intercept_:.2f}")

# Step 6: Plot Regression Line Properly (Sorted Values)
X_sorted = np.sort(X.values, axis=0)
y_line = model.predict(X_sorted)

plt.figure(figsize=(6,4))
plt.scatter(X, y)
plt.plot(X_sorted, y_line)
plt.title("Regression Line (Hours vs Scores)")
plt.xlabel("Hours Studied")
plt.ylabel("Scores")
plt.show()

# Step 7: Make Predictions
y_pred = model.predict(X_test)

results = pd.DataFrame({
    'Actual': y_test.values,
    'Predicted': np.round(y_pred, 2)
})

print("\n📊 Actual vs Predicted Marks:")
print(results)

# Step 8: Model Evaluation
print("\n📈 Model Evaluation:")
print("Mean Absolute Error:", round(mean_absolute_error(y_test, y_pred), 2))
print("R2 Score:", round(r2_score(y_test, y_pred), 3))

# Step 9: Custom Prediction
while True:
    try:
        hours = float(input("\n⏱️ Enter study hours to predict marks (or -1 to exit): "))
        
        if hours == -1:
            print("👋 Exiting program...")
            break
        
        predicted_score = model.predict(pd.DataFrame([[hours]], columns=['Hours']))
        print(f"📘 Predicted Score for {hours} hours = {predicted_score[0]:.2f}")
    
    except ValueError:
        print("⚠️ Please enter a valid number.")