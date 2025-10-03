# 💬 SQL Chatbot with Streamlit

A powerful SQL chatbot that allows you to query any MySQL database using natural language. The chatbot automatically generates SQL queries, executes them, and displays results in both table and pie chart formats.

## 🌟 Features

- **Natural Language Queries**: Ask questions in plain English
- **Automatic SQL Generation**: Converts your questions to SQL queries
- **Smart Visualizations**: Shows pie charts for comparison data
- **Database Agnostic**: Works with any MySQL database
- **Real-time Results**: Instant answers with formatted tables
- **Chat Interface**: Clean, conversational UI
- **Error Handling**: User-friendly error messages

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- MySQL database
- Google API key for Gemini AI

### Installation

1. **Clone or download the project**
```bash
git clone https://github.com/Jeevithamanikandan/chat-with-db.git
cd chat-with-db
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**
Create a `.env` file in the project root:
```env
host=localhost
port=3306
user=root
password=your_password
database=your_database_name
GOOGLE_API_KEY=your_gemini_api_key
```

4. **Run the application**
```bash
streamlit run chatbot.py
```



## 📊 How It Works

### 1. Ask Questions
Type natural language questions like:
- "How many students are in each class?"
- "Show all students with O+ blood group"
- "Count students by department"
- "Who failed in class 10th computer?"

### 2. Automatic Processing
- **SQL Generation**: Converts your question to SQL
- **Query Execution**: Runs the query on your database
- **Smart Display**: Shows tables and pie charts as appropriate

### 3. Results Display
- **Simple Queries**: Table format only
- **Comparison Queries**: Table + Pie Chart side by side



## 📋 Example Queries

### Student Database Examples
- "Show all students"
- "How many students are there?"
- "Who has O+ blood group?"
- "Count students by class"
- "How many failed in geography department?"
- "Show students by department"

### General Database Examples
- "Show all products"
- "Count orders by month"
- "How many customers are there?"
- "List all categories"

## 🎨 UI Features

### Chat Interface
- Clean, modern chat UI
- Conversation history
- Real-time responses
- Error handling

### Data Visualization
- **Tables**: Clean, formatted data display
- **Pie Charts**: Automatic for count/comparison queries
- **Side-by-side**: Table and chart display for better insights

### Smart Detection
- Automatically detects when to show pie charts
- Handles different data types
- Adapts to any database structure

## 🔧 Technical Details

### Dependencies
- `streamlit` - Web interface
- `langchain` - AI/LLM integration
- `langchain-google-genai` - Google Gemini AI
- `mysql-connector-python` - MySQL database connection
- `pandas` - Data manipulation
- `plotly` - Interactive charts
- `python-dotenv` - Environment variables