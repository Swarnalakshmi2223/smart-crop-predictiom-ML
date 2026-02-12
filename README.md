# 🌾 Smart Crop Price Predictor

A machine learning-powered web application that predicts crop prices based on market demand, volume, and location. Built with Streamlit and scikit-learn.

## 📋 Overview

This project helps farmers and traders make informed decisions by predicting crop prices using historical market data. The system analyzes factors like crop type, market location, volume, and demand to estimate prices.

## ✨ Features

- **Real-time Price Prediction**: Get instant price estimates for various crops
- **Interactive Web Interface**: User-friendly Streamlit dashboard
- **Multiple Crop Support**: Predicts prices for Onion, Tomato, Maize, Rice, Potato, and Wheat
- **Location-based Analysis**: Covers major markets including Chennai, Erode, Trichy, Madurai, Salem, and Coimbatore
- **Data-driven Insights**: Powered by machine learning (Decision Tree Regressor)

## 🚀 Technologies Used

- **Python 3.13**
- **Streamlit** - Web application framework
- **scikit-learn** - Machine learning library
- **pandas** - Data manipulation
- **numpy** - Numerical computing
- **joblib** - Model serialization

## 📦 Installation

1. Clone the repository:
```bash
git clone https://github.com/Swarnalakshmi2223/smart-crop-predictiom-ML.git
cd smart-crop-predictiom-ML
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## 🎯 Usage

1. Start the Streamlit application:
```bash
streamlit run app.py
```

2. Open your browser and navigate to:
```
http://localhost:8501
```

3. Select the following parameters:
   - **Crop**: Choose from available crops
   - **Market Location**: Select the market location
   - **Volume**: Enter the volume in tons
   - **Demand Score**: Input demand score (0-100)

4. Click **Predict Price** to get the estimated price per kg

## 📊 Dataset

The model is trained on `smart_market_dataset.csv` containing historical data with the following features:
- Date
- Crop type
- Market location
- Volume (tons)
- Demand score
- Price (₹/kg)

## 🧠 Model Training

The model training process is documented in `Farmer.ipynb` which includes:
1. Data preprocessing and cleaning
2. Feature encoding (Label Encoding for categorical variables)
3. Feature scaling (StandardScaler)
4. Model comparison (Random Forest, Linear Regression, SVM, Decision Tree)
5. Model evaluation using MSE and R² score
6. Feature importance analysis

The final model (`crop_price_predictor.pkl`) uses Decision Tree Regressor for predictions.

## 📁 Project Structure

```
smart-crop-predictiom-ML/
├── app.py                      # Streamlit web application
├── Farmer.ipynb                # Model training notebook
├── requirements.txt            # Project dependencies
├── smart_market_dataset.csv    # Training dataset
├── crop_price_predictor.pkl    # Trained model
└── README.md                   # Project documentation
```

## 🔧 Requirements

```
streamlit==1.31.1
scikit-learn==1.4.0
pandas==1.5.3
numpy==1.24.3
joblib==1.3.2
```

## 📈 Model Performance

The Decision Tree Regressor model provides:
- Price predictions based on market conditions
- Feature importance analysis
- Reliable estimates for agricultural planning

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is open source and available under the MIT License.

## 👤 Author

**Swarnalakshmi**
- GitHub: [@Swarnalakshmi2223](https://github.com/Swarnalakshmi2223)

## 🙏 Acknowledgments

- Dataset compiled from agricultural market data
- Built with Streamlit's amazing framework
- Powered by scikit-learn's robust ML algorithms

---

**Note**: This is a prediction tool for educational and reference purposes. Always consult with agricultural experts for critical business decisions.
