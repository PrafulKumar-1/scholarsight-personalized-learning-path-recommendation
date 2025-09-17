import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.ensemble import RandomForestClassifier
from sklearn.neural_network import MLPClassifier

# Generate synthetic student data
np.random.seed(42)
num_students = 100

data = {
    'age': np.random.randint(17, 23, num_students),
    'gender': np.random.choice(['Male', 'Female'], num_students),
    'study_hours': np.random.randint(1, 10, num_students),
    'attendance_rate': np.random.uniform(0.7, 1.0, num_students),
    'prior_grades': np.random.uniform(2.0, 4.0, num_students),
    'extracurricular_activities': np.random.choice(['Yes', 'No'], num_students),
    'honors': np.random.choice([0, 1], num_students, p=[0.7, 0.3])  # 0: No Honors, 1: Honors
}

df = pd.DataFrame(data)

# Preprocessing
label_encoder = LabelEncoder()
df['gender'] = label_encoder.fit_transform(df['gender']) # Male: 1, Female: 0
df['extracurricular_activities'] = label_encoder.fit_transform(df['extracurricular_activities']) # Yes: 1, No: 0

# Feature scaling
numerical_features = ['age', 'study_hours', 'attendance_rate', 'prior_grades']
scaler = StandardScaler()
df[numerical_features] = scaler.fit_transform(df[numerical_features])

# Split data
X = df.drop('honors', axis=1)
y = df['honors']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model training (Logistic Regression)
model = LogisticRegression(random_state=42)
model.fit(X_train, y_train)

# Model evaluation
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy}")
print(classification_report(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))

# Personalized Learning Path Recommendation (Simplified)
def recommend_pathway(student_data):
    """
    Recommends a learning pathway based on student data.
    This is a simplified example and can be expanded with more sophisticated logic.
    """
    study_hours = student_data['study_hours']
    attendance_rate = student_data['attendance_rate']
    prior_grades = student_data['prior_grades']

    if study_hours < 0:
        recommendation = "Focus on time management and study techniques."
    elif attendance_rate < 0:
        recommendation = "Improve attendance and engagement in class."
    elif prior_grades < 0:
        recommendation = "Seek tutoring and review foundational concepts."
    else:
        recommendation = "Continue current study habits and explore advanced topics."

    return recommendation

# Example recommendation for a sample student (using the first student in the test set)
sample_student = X_test.iloc[0].to_dict()
recommendation = recommend_pathway(sample_student)
print(f"\nPersonalized Learning Path Recommendation for Sample Student: {recommendation}")

# Train a Random Forest model for feature importance
rf_model = RandomForestClassifier(random_state=42)
rf_model.fit(X_train, y_train)

# Get feature importances
importances = rf_model.feature_importances_

# Create a DataFrame for feature importances
feature_importances = pd.DataFrame({'Feature': X.columns, 'Importance': importances})
feature_importances = feature_importances.sort_values('Importance', ascending=False)

# Plot feature importances
plt.figure(figsize=(10, 6))
sns.barplot(x='Importance', y='Feature', data=feature_importances)
plt.title('Feature Importances')
plt.show()

# Train a Neural Network model
nn_model = MLPClassifier(random_state=42, max_iter=200)
nn_model.fit(X_train, y_train)

# Evaluate the Neural Network model
nn_y_pred = nn_model.predict(X_test)
nn_accuracy = accuracy_score(y_test, nn_y_pred)
print(f"\nNeural Network Accuracy: {nn_accuracy}")
print(classification_report(y_test, nn_y_pred))
print(confusion_matrix(y_test, nn_y_pred))