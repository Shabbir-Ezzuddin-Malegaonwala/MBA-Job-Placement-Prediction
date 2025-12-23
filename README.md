# MBA Job Placement Prediction System

## 📋 Project Overview
A machine learning-based web application that predicts the likelihood of MBA students securing job placements based on their academic performance, work experience, and other relevant factors.

## 🎯 Features
- **Logistic Regression Model**: Trained on historical placement data
- **Interactive Web Interface**: User-friendly Flask-based application
- **Real-time Predictions**: Instant placement probability assessment
- **Comprehensive Input Parameters**: SSC, HSC, Degree, MBA scores, and more

## 🛠️ Technologies Used
- **Backend**: Python 3.x, Flask
- **Machine Learning**: Scikit-learn, Pandas, NumPy
- **Frontend**: HTML5, CSS3
- **Model Serialization**: Pickle

## 📊 Model Details
- **Algorithm**: Logistic Regression with Column Transformer
- **Features**: Gender, Board scores, Academic percentages, Work experience, Specialization
- **Preprocessing**: Ordinal Encoding for categorical variables
- **Output**: Binary classification (Placed/Not Placed)

## 🚀 Installation & Setup

### Prerequisites
```bash
Python 3.7+
pip
```

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Run the Application
```bash
python base.py
```

The application will be available at `http://localhost:5000`

## 📁 Project Structure
```
├── base.py                 # Flask application
├── templates/
│   ├── home.html          # Input form
│   └── display.html       # Results page
├── coltransformer.pkl     # Trained column transformer
├── logmodel.pkl           # Trained logistic regression model
├── Job_Placement_Data.csv # Training dataset
└── Placement prediction.ipynb # Model training notebook
```

## 💡 Usage
1. Open the web application in your browser
2. Fill in your academic details:
   - Gender
   - SSC percentage and board
   - HSC percentage, board, and stream
   - Degree percentage and type
   - Work experience
   - Employment test percentage
   - MBA specialization and percentage
3. Click "Predict" to get your placement probability

## 📈 Model Performance
The model has been trained and validated on historical MBA placement data with comprehensive feature engineering and preprocessing.

## 🔒 Note
This project is for educational and demonstration purposes. The predictions should not be used as the sole basis for career decisions.

## 👨‍💻 Author
Developed as part of machine learning portfolio projects

## 📝 License
MIT License - Feel free to use this project for learning purposes

---
**Note**: Dataset files and model pickles are not included in the repository due to size constraints. Please train the model using the provided notebook.
