# Phishing Email Detection

A Machine Learning-based Phishing Email Detection System developed using **Python**, **Scikit-learn**, and **Flask**. The application analyzes the content of an email and predicts whether it is **Phishing** or **Safe**.

## Features

- Detects phishing emails using Machine Learning
- Uses TF-IDF for text feature extraction
- Classifies emails as **Phishing** or **Safe**
- Displays prediction through a simple Flask web interface
- Calculates model accuracy
- Generates a confusion matrix during model training

## Technologies Used

- Python 3
- Flask
- Scikit-learn
- Pandas
- Joblib
- HTML
- CSS

## Project Structure

```
Phishing-Email-Detection/
│
├── app.py
├── train_model.py
├── dataset.csv
├── model.pkl
├── vectorizer.pkl
├── templates/
│   └── index.html
└── README.md
```

## Installation

1. Clone the repository

```bash
git clone https://github.com/sankar-arun/Phishing-Email-Detection.git
```

2. Install the required packages

```bash
pip install pandas scikit-learn flask joblib
```

3. Train the model

```bash
python train_model.py
```

4. Run the Flask application

```bash
python app.py
```

5. Open your browser and visit

```
http://127.0.0.1:5000
```

## Sample Input

```
Congratulations!
You have won ₹50,000.
Click here to claim your prize.
```

### Output

```
Phishing
```

## Future Enhancements

- URL feature extraction
- Suspicious keyword detection
- Improved dataset
- Higher prediction accuracy
- Attractive user interface
- Real-time email analysis

## Author

**Sankara Arun**

---

⭐ If you found this project useful, consider giving it a star.
