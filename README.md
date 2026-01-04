# 🏡 Pakistan House Price Predictor

This project is an end-to-end machine learning application to predict house prices in Pakistan. It uses a Random Forest model trained on property listings from Zameen.com.

## 🌟 Features
- **Dataset**: Real estate listings from major Pakistani cities (Lahore, Karachi, Islamabad, etc.).
- **Model**: Random Forest Regressor for accurate price estimation.
- **Frontend**: Interactive **Streamlit** app for easy user interaction.
- **Flexible Units**: Supports Area input in **Marla**, **Kanal**, or **Sq. Feet**.
- **Formatted Output**: Displays prices in **Crore**, **Lakh**, or **PKR**.

## 🛠️ Installation

1.  **Clone the repository** (if not already done).
2.  **Create and activate a virtual environment**:
    ```powershell
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    ```
3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## 🚀 Usage

### 1. Train the Model
If you need to retrain the model or download the data, open `model_training.ipynb` in Jupyter/VS Code and run all cells.

This will:
- Download `house_prices.csv`.
- Clean and preprocess the data (handle missing values, convert Marla to SqFt).
- Train a Random Forest model.
- Save `pakistan_model.pkl` and `columns.json`.

### 2. Run the App
Start the Streamlit interface:
```bash
streamlit run app.py
```
Open your browser at `http://localhost:8501`.

## 📊 Model Details
- **Features Used**: City, Location, Property Type, Bedrooms, Baths, Area (SqFt).
- **Target**: Price (PKR).

## 📁 Project Structure
- `app.py`: Main Streamlit application.
- `model_training.ipynb`: Notebook for data downloading, cleaning, and model training.
- `requirements.txt`: Python dependencies.
- `house_prices.csv`: Dataset (downloaded automatically).
- `pakistan_model.pkl`: Trained model artifact.
- `columns.json`: Feature columns metadata.
