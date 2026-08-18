# 🛡️ EMAIL/SMS Shield — SMS Spam Detection

An end-to-end Machine Learning project that classifies SMS messages as **Spam** or **Ham (Normal)** using Natural Language Processing and Machine Learning.

The project includes data preprocessing, exploratory data analysis, NLP text processing, TF-IDF feature extraction, model training, evaluation, and deployment using Streamlit.

## 🚀 Live Demo

🔗 **Live Application:**  
https://email-spam-shield-by-dhanansai.streamlit.app

🔗 **GitHub Repository:**  
https://github.com/dhanansai/Email-spam-Shield.git

---

## 📌 Project Overview

Spam and fraudulent EMAIL/SMS messages are common and can contain unwanted advertisements, scams, or suspicious links.

The goal of this project is to build a machine learning model that can automatically classify an SMS message as:

- 🚨 **Spam**
- ✅ **Ham / Normal**

The trained model is integrated into a Streamlit web application where users can enter an SMS and receive an instant prediction.

---

## ✨ Features

- 📩 SMS Spam/Ham classification
- 🧹 Text preprocessing using NLP
- 🔤 Tokenization
- 🛑 Stopword removal
- ✂️ Stemming
- 📊 TF-IDF feature extraction
- 🤖 Machine Learning classification
- 📈 Model evaluation using multiple metrics
- 🎨 Interactive Streamlit UI
- 🌐 Live web deployment

---

## 🔄 Machine Learning Workflow

```text
SMS Dataset
     ↓
Data Cleaning
     ↓
Exploratory Data Analysis
     ↓
Text Preprocessing
     ↓
Tokenization
     ↓
Stopword & Punctuation Removal
     ↓
Stemming
     ↓
TF-IDF Vectorization
     ↓
Train/Test Split
     ↓
Model Training
     ↓
Model Evaluation
     ↓
Multinomial Naive Bayes
     ↓
Pickle Model & Vectorizer
     ↓
Streamlit Application
     ↓
🌐 Deployment
```

---

## 🧠 NLP Preprocessing

The SMS text goes through several preprocessing steps before being given to the machine learning model.

### 1. Lowercasing

Converts all text into lowercase to maintain consistency.

### 2. Tokenization

Splits the SMS into individual words/tokens.

### 3. Special Character Removal

Removes unnecessary characters and punctuation.

### 4. Stopword Removal

Removes common English words that provide less useful information for classification.

### 5. Stemming

Reduces words to their root/stem form.

Example:

```text
playing → play
played  → play
```

---

## 📊 Feature Extraction — TF-IDF

Machine learning algorithms cannot directly understand raw text.

Therefore, I used **TF-IDF (Term Frequency–Inverse Document Frequency)** to convert processed SMS text into numerical features.

TF-IDF gives higher importance to words that are useful for distinguishing between messages.

---

## 🤖 Machine Learning Model

Several machine learning algorithms were explored during the project.

The final application uses:

### Multinomial Naive Bayes

Multinomial Naive Bayes is well suited for text classification problems because it works effectively with word-frequency-based features such as TF-IDF.

The trained model was saved using Python's `pickle` module.

```text
model.pkl
vectorizer.pkl
```

---

## 📈 Model Evaluation

The model was evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score

### Final Model Performance

| Metric | Score |
|---|---:|
| Accuracy | ADD YOUR SCORE |
| Precision | ADD YOUR SCORE |
| Recall | ADD YOUR SCORE |
| F1-Score | ADD YOUR SCORE |

> Replace the values above with the actual scores from your project. Don't use estimated values.

---

## 🖥️ Application

The application was developed using **Streamlit**.

Users can enter an SMS message and click **Analyze Message** to get an instant prediction.

### Example — Normal SMS

```text
Hey bro, let go for coffee
```

### Prediction

```text
✅ HAM / NORMAL MESSAGE
```

### Example — Spam SMS

```text
Congratulations! You have won a free prize. Call now!
```

### Prediction

```text
🚨 SPAM MESSAGE DETECTED
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| NLTK | NLP preprocessing |
| Scikit-learn | Machine Learning |
| Matplotlib | Data visualization |
| Seaborn | Data visualization |
| TF-IDF | Text feature extraction |
| Multinomial Naive Bayes | Classification |
| Pickle | Model serialization |
| Streamlit | Web application |
| GitHub | Version control & repository |
| Streamlit Community Cloud | Deployment |

---

## 📂 Project Structure

```text
SMS-SPAM/
│
├── main.py
├── model.pkl
├── vectorizer.pkl
├── requirements.txt
├── README.md
├── .gitignore
└── SMS_Spam_Detection.ipynb
```

---

## ⚙️ Run Locally

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project

```bash
cd sms-spam-detector
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit application

```bash
streamlit run main.py
```

The application will open in your browser.

---

## 📚 What I Learned

Through this project, I gained practical experience in:

- Data cleaning and preprocessing
- Exploratory Data Analysis
- Natural Language Processing
- Text tokenization
- Stopword removal
- Stemming
- TF-IDF vectorization
- Machine Learning model training
- Model evaluation
- Model serialization using Pickle
- Building a Streamlit application
- Deploying a Machine Learning project
- Using Git and GitHub

---

## 🔮 Future Improvements

Some possible improvements for future versions:

- Add more diverse SMS datasets
- Improve detection of newly emerging spam patterns
- Add probability/confidence visualization
- Experiment with advanced NLP models
- Add multilingual SMS support
- Improve UI and user experience
- Add model monitoring and retraining

---

## 👨‍💻 Author

**Your Name**

Built as an end-to-end Machine Learning and NLP project.

### Connect with me

- 💼 LinkedIn: YOUR_LINKEDIN_URL
- 🐙 GitHub: YOUR_GITHUB_URL

---

## ⭐ Support

If you found this project useful, consider giving the repository a ⭐ on GitHub!
