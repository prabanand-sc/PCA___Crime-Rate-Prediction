import gradio as gr
import pandas as pd
import joblib

# 🔹 Load your trained model (make sure you trained with top_features only)
model = joblib.load("crime_model.pkl")

# 🔹 Top 10 features from PCA ranking
top_features = [
    "whitePerCap",
    "PctBSorMore",
    "NumUnderPov",
    "agePct12t29",
    "OwnOccHiQuart",
    "MalePctDivorce",
    "NumIlleg",
    "TotalPctDiv",
    "PersPerRentOccHous",
    "PctOccupManu"
]

# 🔹 Prediction function
def predict_crime_rate(*inputs):
    # Convert inputs to DataFrame
    data = pd.DataFrame([inputs], columns=top_features)
    # Make prediction
    prediction = model.predict(data)[0]
    return f"🔮 Predicted Violent Crimes Per Pop: {prediction:.3f}"

# 🔹 Build Gradio input components (Number inputs for each feature)
inputs = [gr.Number(label=feature) for feature in top_features]

# 🔹 Gradio app
demo = gr.Interface(
    fn=predict_crime_rate,
    inputs=inputs,
    outputs="text",
    title="Crime Rate Prediction App",
    description="""
    Enter values for the top 10 most important features (based on PCA analysis).
    The trained model will predict the **ViolentCrimesPerPop** crime rate.
    """,
    theme="default"
)

if __name__ == "__main__":
    demo.launch()
