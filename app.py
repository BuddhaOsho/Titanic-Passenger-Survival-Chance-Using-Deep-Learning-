import streamlit as st
import pandas as pd
import pickle
from tensorflow.keras.models import load_model

st.title("Titanic Survival Prediction")

pclass=st.slider("Enter the Passenger class for the user",1,3)
sex=st.selectbox("Enter the Sex for the user",["male","female"])
sibsp=st.slider("Enter the number of siblings/spouses for the user",0,8)
parch=st.slider("Enter the number of parents/children for the user",0,6)
fare=st.number_input("Enter the fare for the user")
embarked = st.selectbox("Enter the port of embarkation for the user",["Southhampton","Cherbourg","Queenstown"])
data =pd.DataFrame([{
    "Pclass":pclass,
    "Sex":sex,
    "SibSp":sibsp,
    "Parch":parch,
    "Fare":fare,
    "Embarked":embarked
}])

model = load_model("model.h5")

with open("label_encoder.pkl","rb") as file:
    label = pickle.load(file)

with open ("One_Hot_Encoder.pkl","rb") as file:
    one_hot = pickle.load(file)

with open ("Standard_Scaler.pkl","rb") as file:
    scaler = pickle.load(file)

data["Sex"]=label.transform(data["Sex"])
embarked = one_hot.transform(data[["Embarked"]])
embarked = pd.DataFrame(embarked,columns=one_hot.get_feature_names_out())
data = pd.concat([data.drop(columns=["Embarked"]),embarked],axis=1)



data[["Pclass","SibSp","Parch","Fare"]]=scaler.transform(data[["Pclass","SibSp","Parch","Fare"]])

y=model.predict(data)

y=y[0][0]

def predict_survival(y):
    if y > 0.5:
        return "The user survived"
    else:
        return "The user did not survive"

if st.button("Predict"):
    st.write("Probablity of Passener Survival Chance",y)
    st.write(predict_survival(y))

