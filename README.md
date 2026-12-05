# Twitter Sentiment Analysis Using Machine Learning

## Project Overview

Twitter Sentiment Analysis is a Machine Learning and Natural Language Processing (NLP) project that analyzes tweets and classifies them into three sentiment categories:

- **Positive** – Tweets expressing happiness, satisfaction, or positive opinions.
- **Negative** – Tweets expressing dissatisfaction, anger, or negative opinions.
- **Neutral** – Tweets expressing neither positive nor negative sentiment.

The project uses TF-IDF for text feature extraction and compares four Machine Learning algorithms to identify the best-performing sentiment classification model.

An interactive web application is developed using Streamlit and deployed using Render.

## Objectives

- Analyze textual data from Twitter.
- Perform text preprocessing and cleaning.
- Extract meaningful features using TF-IDF.
- Train and compare multiple Machine Learning algorithms.
- Evaluate model performance using standard classification metrics.
- Develop an interactive sentiment prediction application.
- Deploy the application using Render.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Google Colab | Development environment |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| NLTK | Text preprocessing |
| Scikit-learn | Machine Learning |
| TF-IDF | Feature extraction |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Streamlit | Web application |
| Joblib | Model serialization |
| GitHub | Version control |
| Render | Application deployment |

## Dataset

**Dataset:** TweetEval Sentiment Dataset

**Source:** https://huggingface.co/datasets/cardiffnlp/tweet_eval

The dataset contains three sentiment classes:

| Label | Sentiment |
|---|---|
| 0 | Negative |
| 1 | Neutral |
| 2 | Positive |

Dataset splits:

- Training dataset
- Validation dataset
- Testing dataset

The dataset is used to train, validate, and evaluate the sentiment classification models.

## Project Workflow

1. Dataset Collection
2. Exploratory Data Analysis (EDA)
3. Text Preprocessing
4. Duplicate Removal
5. TF-IDF Feature Extraction
6. Machine Learning Model Training
7. Model Comparison
8. Model Evaluation
9. Model Saving
10. Streamlit Application Development
11. Deployment using Render

## Machine Learning Algorithms

Four classification algorithms are implemented:

### 1. Logistic Regression
A supervised learning algorithm used for multiclass sentiment classification.

### 2. Multinomial Naive Bayes
A probabilistic classification algorithm commonly used for text classification.

### 3. Support Vector Machine (SVM)
A classification algorithm that finds decision boundaries between different sentiment classes. We use LinearSVC.

### 4. Random Forest
An ensemble learning algorithm that combines multiple decision trees to make predictions.

The models are compared using validation performance, and the best model is selected based on weighted F1-score.

## Evaluation Metrics

The following metrics are used to evaluate model performance:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix
- Classification Report

The final model is evaluated on the separate test dataset.

## Project Structure

```text
Twitter-Sentiment-Analysis/
│
├── app.py
├── sentiment_model.pkl
├── tfidf_vectorizer.pkl
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/krishnagarg2710/Twitter-Sentiment-Analysis.git
```

### 2. Navigate to the Project Directory

```bash
cd Twitter-Sentiment-Analysis
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open locally in your browser.

## Application Features

- User-friendly Streamlit interface.
- Accepts custom tweet input.
- Cleans the input text automatically.
- Converts text into TF-IDF features.
- Predicts Positive, Negative, or Neutral sentiment.
- Displays the prediction interactively.

## Deployment

The application is deployed using **Render**.

Deployment configuration:

- **Platform:** Render
- **Framework:** Streamlit
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:**

```bash
streamlit run app.py --server.address 0.0.0.0 --server.port $PORT --server.headless true
```

Add your live Render application URL here:

**Live Demo:** https://twitter-sentiment-analysis-1-7jng.onrender.com

## Future Enhancements

- Integrate deep learning models such as LSTM and BERT.
- Improve classification performance.
- Add real-time tweet analysis.
- Develop sentiment visualization dashboards.
- Support multiple languages.
- Add confidence scores for predictions.

## Conclusion

This project demonstrates how Natural Language Processing and Machine Learning can be used to analyze social media opinions. By comparing four classification algorithms and developing an interactive Streamlit application, the project provides an end-to-end implementation of a sentiment analysis system.

## Author :- KRISHNA GARG

**Project:** Twitter Sentiment Analysis Using Machine Learning

**Tools:** Python, NLP, Machine Learning, Streamlit, Render

