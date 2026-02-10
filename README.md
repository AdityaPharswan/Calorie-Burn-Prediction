# Calorie Burn Predictor

A minimalistic web application that predicts the number of calories burned during exercise using machine learning. Built with Streamlit and XGBoost, featuring a warm coffee-themed color palette for an elegant user experience.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)
![XGBoost](https://img.shields.io/badge/XGBoost-ML-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## Overview

This project uses the XGBoost regression algorithm to predict calories burned based on various physiological and exercise parameters. The web interface is built with Streamlit, providing an intuitive and visually appealing way to interact with the machine learning model.

## Features

- **Accurate Predictions**: Uses XGBoost regression model trained on exercise and calorie data
- **User-Friendly Interface**: Clean, minimalistic design with coffee-themed colors
- **Real-Time Results**: Instant calorie burn predictions
- **Session Summary**: Displays key metrics including duration, heart rate, and calories per minute
- **Data Exploration**: View sample dataset directly in the app
- **Responsive Design**: Works seamlessly on different screen sizes

## Design

The application features a warm **coffee-themed color palette**:
- **#561C24** - Dark burgundy (buttons, primary elements)
- **#6D2932** - Medium burgundy (headers, accents)
- **#C7B7A3** - Beige (borders, secondary elements)
- **#E8D8C4** - Light cream (background)

## Technology Stack

- **Frontend**: Streamlit
- **Machine Learning**: XGBoost Regressor
- **Data Processing**: Pandas, NumPy
- **Model Training**: Scikit-learn

## Dataset

The model is trained on two datasets:
- `exercise.csv` - Contains user exercise data (Gender, Age, Height, Weight, Duration, Heart Rate, Body Temperature)
- `calories.csv` - Contains corresponding calories burned

## Input Parameters

The model predicts calorie burn based on:
- **Gender** (Male/Female)
- **Age** (10-100 years)
- **Height** (120-230 cm)
- **Weight** (30-200 kg)
- **Exercise Duration** (1-300 minutes)
- **Heart Rate** (60-200 bpm)
- **Body Temperature** (36-42°C)

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/calorie_burn_prediction.git
cd calorie_burn_prediction
```

### Step 2: Create Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- streamlit
- numpy
- pandas
- xgboost
- scikit-learn

### Step 4: Run the Application

```bash
streamlit run app.py
```

The application will automatically open in your default web browser at `http://localhost:8501`

## Usage

1. **Enter Your Details**: Fill in your personal information in the input fields
   - Select your gender
   - Enter your age, height, and weight
   
2. **Exercise Information**: Provide details about your exercise session
   - Duration of your workout
   - Your average heart rate during exercise
   - Your body temperature

3. **Get Prediction**: Click the **"Predict Calories"** button

4. **View Results**: 
   - See your predicted total calories burned
   - View session summary with key metrics
   - Check average calories burned per minute

5. **Explore Data** (Optional): Click on **"View Sample Dataset"** to see the training data

## Project Structure

```
calorie_burn_prediction/
│
├── app.py                    # Main Streamlit application
├── calories.csv              # Calorie data
├── exercise.csv              # Exercise data
├── requirements.txt          # Python dependencies
├── README.md                 # Project documentation
└── calorie_burn_prediction.py  # Original model training script
```

## Model Information

- **Algorithm**: XGBoost Regressor
- **Features**: 7 input parameters
- **Training Split**: 80% training, 20% testing
- **Random State**: 42 (for reproducibility)

## Screenshots

The app features:
- Clean input form with coffee-themed styling
- Gradient result display box
- Session summary with three key metrics
- Expandable dataset preview

## Troubleshooting

### Common Issues

**Issue**: `ModuleNotFoundError: No module named 'streamlit'`
- **Solution**: Make sure you've activated your virtual environment and installed dependencies with `pip install -r requirements.txt`

**Issue**: `FileNotFoundError: [Errno 2] No such file or directory: 'calories.csv'`
- **Solution**: Ensure you're running the app from the project directory where CSV files are located

**Issue**: App doesn't open in browser
- **Solution**: Manually navigate to `http://localhost:8501` in your browser

**Issue**: Port 8501 already in use
- **Solution**: Stop other Streamlit instances or use a different port:
  ```bash
  streamlit run app.py --server.port 8502
  ```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Future Enhancements

- [ ] Add more exercise types and activities
- [ ] Include BMI calculator
- [ ] Export prediction history to CSV
- [ ] Add visualization charts for trends
- [ ] User authentication and profile management
- [ ] Mobile app version

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Dataset source: Exercise and calorie burn data
- Streamlit for the amazing web framework
- XGBoost for powerful machine learning capabilities

## Contact

For questions or feedback, please open an issue on GitHub.

---

**Built with ❤️ using Streamlit and XGBoost | 2026**
