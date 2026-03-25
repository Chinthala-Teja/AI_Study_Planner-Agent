# 🚀 Setup Checklist

Complete these steps in order to get your AI Study Planner running:

## ✅ Pre-Setup
- [ ] Visit https://openrouter.ai and create free account
- [ ] Copy your API key

## ✅ Environment Setup
- [ ] Navigate to `study_planner_agent` folder
- [ ] Copy `.env.example` to `.env`
- [ ] Paste API key in `.env` file:
  ```
  OPENROUTER_API_KEY=paste_your_key_here
  ```

## ✅ Python Setup
- [ ] Open terminal/PowerShell in project folder
- [ ] Create virtual environment:
  ```bash
  python -m venv .venv
  ```
- [ ] Activate it:
  ```bash
  # Windows:
  .venv\Scripts\activate
  # Mac/Linux:
  source .venv/bin/activate
  ```
- [ ] Install dependencies:
  ```bash
  pip install -r requirements.txt
  ```

## ✅ Verify API Key (IMPORTANT!)
Before running the application, test if your API key works:

```bash
python test_api.py
```

**Expected output:**
- ✅ At least one model shows "WORKS! ✓"
- If all models fail: Your API key is invalid or has no credits
- If some work: Note the working model(s)

## ✅ Run Application
- [ ] Start backend:
  ```bash
  python main.py
  ```
- [ ] Wait for: `Uvicorn running on http://127.0.0.1:8000`
- [ ] Open browser to: http://localhost:8000
- [ ] You should see the beautiful Study Planner interface!
- [ ] ⚠️ First request may take 10-30 seconds (AI processing)

## ✅ First Test
- [ ] Fill in the form with sample data:
  - Exam: "Sample Exam"
  - Days: 21
  - Hours per day: 6
  - Topics: Add 3-5 topics
- [ ] Click "✨ Generate Study Plan"
- [ ] Wait for AI response (check terminal for status)
- [ ] See your personalized study plan!
- [ ] Try downloading as JSON
- [ ] If error: Check terminal output for specific error message

## 🎯 What's Included

✅ **models.py** - Pydantic data validation models  
✅ **ai_agent.py** - OpenRouter API integration  
✅ **main.py** - FastAPI backend with 2 endpoints  
✅ **static/index.html** - Beautiful web interface  
✅ **static/style.css** - Professional styling  
✅ **static/script.js** - Frontend logic  
✅ **README.md** - Full documentation  

## 🎓 Key Learning Points

- **Pydantic**: Data validation and structured output
- **FastAPI**: Modern Python web framework
- **OpenRouter**: Access to free LLMs via unified API
- **Frontend**: HTML/CSS/JavaScript integration
- **Full Stack**: Complete web application

## 📊 Architecture

```
User Input (Web Form)
        ↓
  Frontend (HTML/JS)
        ↓
  FastAPI Backend (Python)
        ↓
  AI Agent (models.py)
        ↓
  OpenRouter API (Mistral 7B)
        ↓
  Pydantic Validation
### **API Key Error?**
   - Run: `python test_api.py`
   - If all models fail (❌): 
     - Check `.env` file exists and has correct key format
     - Verify key is pasted correctly (no spaces)
     - Visit https://openrouter.ai/account/credits
     - Add payment method or get new free key
   - If some work (✅): 
     - Update MODEL in `ai_agent.py` to working model
     - Restart backend

### **Connection Error?**
   - Is backend running? (`python main.py`)
   - Is port 8000 available?
   - Try: http://127.0.0.1:8000 instead of localhost

### **JSON Parsing Error?**
   - Check test_api.py passes with your model
   - Check internet connection
   - Try refreshing page and submitting again
   - Check browser console for more details

### **Terminal shows API errors?**
   - ❌ 404: Model not available - check test_api.py
   - ❌ 401: API key invalid - check .env
   - ⏱️ 429: Rate limited - wait a moment and retry
   - 🔍 Other errors shown with debug info

## 📊 Architecture Visualization

```
User -> Web Form (HTML/JS)
         ↓
    Browser API Call (POST /api/generate-plan)
         ↓
    FastAPI Backend (main.py)
         ↓
    Validation (StudyPlanRequest)
         ↓
    AI Agent (ai_agent.py)
         ↓
    OpenRouter API (Meta Llama 3 8B / GPT-3.5)
         ↓
    JSON Response
         ↓
    Parse & Extract JSON (handles markdown blocks)
         ↓
    Pydantic Validation (StudyPlan model)
         ↓
    Return JSON Response
         ↓
    Display in UI (tabs, colors, export)
```

