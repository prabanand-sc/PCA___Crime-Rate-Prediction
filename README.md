# 🕵️‍♂️ Crime Rate Prediction using PCA & ML  

This project predicts the **Violent Crimes Per Population (ViolentCrimesPerPop)** using machine learning.  
We use **PCA (Principal Component Analysis)** to identify the **top 10 most important features**, then train a predictive model and deploy it with **Gradio** for user interaction.  

---

## 🌐 Live Demo  
🔗 [Try the App Here](https://huggingface.co/spaces/GokulV/crime-rate-prediction/) *(replace with your Hugging Face Spaces / local URL)*  

---

## 📸 Screenshots  

### 🔹 Gradio App  
![Gradio UI](images/gradioui.png)  

### 🔹 PCA Variance Explained  
![PCA Variance](images/pca-variance.png)  

### 🔹 PCA Scatter Plot  
![PCA Scatter](images/pc1vspc2-target.png)  

---

## 🚀 Features  
- 📊 PCA-based **feature importance ranking**  
- 🏆 Uses **top 10 features** only (better accuracy + simpler inputs)  
- 🤖 Machine Learning model (**RandomForest**)  
- 🌐 Interactive **Gradio UI** for predictions  
- 💾 Exported reduced dataset (`crime_data_reduced.csv`)  

---

## 📂 Project Structure  
```
├── app.py                   # Gradio app for user input & prediction
├── train_model.py           # Train model using top 10 features
├── crime_model.pkl          # Saved trained model
├── crime_data_reduced.csv   # Dataset with top 10 features + target
├── assets/                  # Screenshots & plots
│   ├── gradio_ui.png
│   ├── pca_variance.png
│   └── pca_scatter.png
├── README.md                # Project documentation
```

---

## ⚙️ Installation  

1. Clone the repo:  
   ```bash
   git clone https://github.com/Gokul-bit165/PCA-Task.git
   cd crime-rate-prediction
   ```

2. Install dependencies:  
   ```bash
   pip install -r requirements.txt
   ```

3. Make sure you have **Python 3.8+** and **scikit-learn** installed.  

---

## 📊 Before and After PCA Metrics  

| Model       | MSE       | R² Score   |  
|-------------|-----------|------------|  
| Before PCA  | 2.216419  | -45.275910 |  
| After PCA   | 0.017162  | 0.641677   |  

---

## 🏋️ Training the Model  
Run the training script to:  
- Select top 10 features  
- Train a **RandomForestRegressor**  
- Save the trained model (`crime_model.pkl`)  
- Export reduced dataset (`crime_data_reduced.csv`)  

```bash
python train_model.py
```

✅ **Final Metrics after Top Features Selection:**  
```
Mean Squared Error: 0.0032665800250626566
R² Score: 0.9317981190931869
```

---

## 🎯 Running the Gradio App  
Start the interactive UI:  
```bash
python app.py
```

This will open a browser tab → Enter values for the top 10 features → Get predicted **crime rate**.  

---

## 🔑 Top 10 PCA-Ranked Features  
1. `whitePerCap`  
2. `PctBSorMore`  
3. `NumUnderPov`  
4. `agePct12t29`  
5. `OwnOccHiQuart`  
6. `MalePctDivorce`  
7. `NumIlleg`  
8. `TotalPctDiv`  
9. `PersPerRentOccHous`  
10. `PctOccupManu`  

---

## 📊 Example Prediction  

Input values:  
```
whitePerCap: 0.12
PctBSorMore: 0.34
NumUnderPov: 0.07
...
```

Output:  
```
🔮 Predicted Violent Crimes Per Pop: 0.235
```

---

## 🛠️ Tech Stack  
- **Python**  
- **Pandas / NumPy**  
- **Scikit-learn**  
- **Gradio** (for UI)  
- **Matplotlib / Seaborn** (for analysis)  

---

## 📜 License  
This project is open-source under the **MIT License**.  
