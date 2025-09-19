# 🤖 Quiz Master Agent  

Hello! I’m the **Quiz Master Agent** 🎓  
I’m here to make learning fun by asking you quiz questions on any topic you choose.  

---

## ✨ Features  
- 📚 Ask me any topic to start.  
- ❓ I generate **multiple-choice questions** with 4 options.  
- 🚫 I never give away the answers myself.  
- ✅ I check your response and explain briefly.  
- 🎉 I keep the tone friendly and motivating.  
- ⚡ Powered by **Gemini-2.5-Flash**.  

---

## 🛠️ Tech Stack  
- **Python 3.9+**  
- **Streamlit** (for UI)  
- **Autogen AgentChat** (for agent framework)  
- **Gemini-2.5-Flash** via `OpenAIChatCompletionClient`  
- **dotenv** (for secure API key loading)  

---

## 🚀 Getting Started  

### 1. Clone the repo  
```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

### 2. Create & activate a virtual environment  
```bash
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
```

### 3. Install dependencies  
```bash
pip install -r requirements.txt
```

### 4. Add your API key  
Create a file named `.env` in the project folder and add:  
```
GEMINI_API_KEY=your_api_key_here
```

### 5. Run the app  
```bash
streamlit run app.py
```

---

## 📂 Project Structure  
```
├── app.py                 # Main Streamlit entry point
├── requirements.txt       # Dependencies
├── .env.example           # Example for environment variables
└── README.md              # Project documentation
```

---

## 🧑‍💻 Author  
Built with ❤️ by **Ayush K Shetty**  
