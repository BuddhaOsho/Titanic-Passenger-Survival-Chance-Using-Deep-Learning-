Titanic Passenger Survival Prediction using Artificial Neural Network (ANN)
PythonTensorFlowStreamlit

📌 Project Overview
This project uses an Artificial Neural Network (ANN) to predict whether a passenger aboard the Titanic would have survived based on various features such as age, gender, passenger class, fare, and family information.

The model is trained on the famous Titanic dataset and deployed using Streamlit, providing an interactive web application where users can input passenger details and instantly receive survival predictions.

🎯 Objective
The goal of this project is to:

Apply Deep Learning techniques to a real-world classification problem.
Build and train an Artificial Neural Network (ANN).
Perform data preprocessing and feature engineering.
Deploy a machine learning model using Streamlit.
Create an interactive user interface for prediction.
🛠️ Technologies Used
Python
TensorFlow / Keras
Pandas
NumPy
Scikit-learn
Streamlit
Matplotlib
Seaborn
📊 Dataset
The project utilizes the Titanic Dataset, which contains information about passengers aboard the RMS Titanic.

Features Used:
Passenger Class (Pclass)
Gender (Sex)
Age
SibSp (Number of siblings/spouses aboard)
Parch (Number of parents/children aboard)
Fare
Embarked Port
Target Variable
Survived
1 = Survived
0 = Did Not Survive

🧠 Model Architecture
The prediction model is built using an Artificial Neural Network (ANN):

Input Layer
Hidden Dense Layer with ReLU Activation
Hidden Dense Layer with ReLU Activation
Output Layer with Sigmoid Activation
Loss Function
Binary Crossentropy
Optimizer
Adam
Evaluation Metric
Accuracy
🚀 Streamlit Application
The web app allows users to:

✅ Enter passenger information

✅ Predict survival probability

✅ Get instant results through an interactive interface

Live Demo
🔗 https://buddhaosho.streamlit.app/

📂 Project Structure
Titanic-Passenger-Survival-Chance-Using-ANN/
│
├── app.py
├── model.h5
├── scaler.pkl
├── requirements.txt
├── Titanic-Dataset.csv
├── notebooks/
│   ├── project.ipynb
│   └── predict.ipynb
│
└── README.md
⚙️ Installation
Clone the Repository
git clone https://github.com/BuddhaOsho/Titanic-Passenger-Survival-Chance-Using-Deep-Learning-.git
Navigate to Project Directory
cd Titanic-Passenger-Survival-Chance-Using-Deep-Learning-
Install Dependencies
pip install -r requirements.txt
Run Streamlit App
streamlit run app.py
📈 Sample Prediction
Input
Feature	Value
Pclass	1
Sex	Female
Age	28
Fare	85
SibSp	0
Parch	0
Output
Survival

## 👨‍💻 Author

**Pritesh Wankhade**

- GitHub: https://github.com/BuddhaOsho
- Streamlit App: https://buddhaosho.streamlit.app/

---

⭐ If you found this project useful, consider giving it a star on GitHub!
