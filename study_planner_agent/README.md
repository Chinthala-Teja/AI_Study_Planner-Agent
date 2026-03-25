# 📚 Study Planner AI Agent

An intelligent study planning system that converts your syllabus into an optimized, day-by-day study schedule using AI.

## 🎯 Problem It Solves

Students struggle to convert "I have X syllabus and Y days" into a clear, optimized study plan. This AI Agent solves:
- **What to study first?** (Priority ranking)
- **How much per day?** (Time allocation)
- **How to cover everything?** (Complete syllabus coverage)
- **When to revise?** (Smart revision schedule)

## ✨ Features

✅ **AI-Powered Planning**: Uses Meta Llama 3 8B via OpenRouter (with GPT-3.5 alternative)  
✅ **Pydantic Validation**: Structured, validated output with error handling  
✅ **Interactive Web UI**: Beautiful, responsive interface  
✅ **Daily Breakdown**: Detailed day-by-day plan with time allocation  
✅ **Smart Revision Schedule**: Built-in revision strategy  
✅ **JSON Export**: Download your plan for sharing  
✅ **Robust JSON Parsing**: Handles markdown-formatted AI responses  
✅ **Comprehensive Error Messages**: Clear debugging information  

## 🏗️ Project Structure

```
study_planner_agent/
├── models.py              # Pydantic models for data validation
├── ai_agent.py            # AI logic using OpenRouter API
├── main.py                # FastAPI backend server
├── requirements.txt       # Python dependencies
├── test_api.py            # API testing script for model validation
├── .env.example           # Environment template
├── .vscode/
│   └── settings.json      # VS Code environment configuration
└── static/
    ├── index.html         # Web interface
    ├── style.css          # Responsive styling
    └── script.js          # Frontend logic & form handling
```

## 🚀 Quick Start Guide

### Step 1: Get Your API Key

1. Visit **https://openrouter.ai/**
2. Sign up (free)
3. Copy your API key from the dashboard
4. Keep it safe!

### Step 2: Set Up Environment

```bash
# Navigate to project directory
cd study_planner_agent

# Copy the example env file
copy .env.example .env

# Edit .env and paste your API key
# OPENROUTER_API_KEY=your_actual_key_here
```

### Step 3: Install Dependencies

```bash
# Create virtual environment (recommended)
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
# Start the server
python main.py
```

You should see:
```
Uvicorn running on http://127.0.0.1:8000
```

### Step 5: Use It!

1. Open browser: **http://localhost:8000**
2. Fill in:
   - Exam name (e.g., "Data Structures")
   - Days available (e.g., 21)
   - Study hours per day (e.g., 6)
   - Topics/chapters (one per line)
3. Click **"✨ Generate Study Plan"**
4. Wait 10-30 seconds for AI to create your plan
5. Review the plan, download as JSON!

---

## 📋 How It Works

### 1. **Input Processing**
User provides:
- Syllabus topics
- Days available
- Available hours per day
- Exam name

### 2. **AI Processing**
- Creates a detailed prompt for Mistral 7B
- Asks LLM to optimize study schedule
- Requests specific JSON structure

### 3. **Validation with Pydantic**
- Validates all output against `StudyPlan` model
- Ensures data types and structure
- Provides type safety

### 4. **Frontend Display**
- Shows tabbed daily plans
- Displays milestones, revision schedule
- Allows JSON download

---

## 🔧 Key Technical Decisions

### Why Pydantic?
- **Type Safety**: Catches errors early
- **Validation**: Ensures data quality from AI
- **Auto Docs**: Self-documenting models
- **JSON Serialization**: Seamless API integration

### Why FastAPI?
- **Fast**: High performance
- **Modern**: Built on Python 3.6+ features
- **Auto Documentation**: Swagger UI included
- **Easy CORS**: Frontend communication works smoothly

### Why OpenRouter?
- **Free Models**: No need for API keys from multiple providers
- **Unified Interface**: Single API for many models
- **Cost Effective**: Free tier available
- **Reliable**: Well-maintained service

---

## 📊 Example Output

```json
{
  "title": "DSA Intensive - 21 Days",
  "total_days": 21,
  "total_topics": 8,
  "overall_strategy": "Focus on fundamentals first 7 days, advanced topics next 7 days, then comprehensive revision.",
  "daily_plans": [
    {
      "day": 1,
      "date": "Day 1",
      "topics": ["Arrays", "Linked Lists"],
      "time_allocation": {
        "Arrays": 180,
        "Linked Lists": 120
      },
      "total_hours": 5,
      "priority": "HIGH"
    }
    // ... more days
  ],
  "revision_schedule": {
    "Week 1": ["Arrays", "Linked Lists"],
    "Week 2": ["Trees", "Graphs"],
    "Week 3": ["All topics"]
  },
  "resources_suggested": ["GeeksforGeeks", "LeetCode", "YouTube tutorials"]
}
```

---

## 🐛 Troubleshooting

### Issue: "API Key Error"
**Solution**: Check your `.env` file has correct API key from OpenRouter

### Issue: "Connection Refused"
**Solution**: Make sure backend is running (`python main.py`)

### Issue: "CORS Error"
**Solution**: Already handled in code, but ensure you're accessing http://localhost:8000

### Issue: "JSON Parse Error"
**Solution**: Sometimes AI formats improperly. Check OpenRouter quota/limits

---

## 📝 Pydantic Models Explained

### StudyPlanRequest
Input validation model that ensures user provides:
- List of topics
- Days available
- Daily hours

### DailyPlan
Represents one day's study schedule:
- Topics to cover
- Time allocation per topic
- Revision topics from previous days
- Priority level

### StudyPlan
Complete output model containing:
- Strategy overview
- List of daily plans
- Revision schedule
- Milestones
- Resources

---

## 🎨 Frontend Features

- **Responsive Design**: Works on desktop, tablet, mobile
- **Tab Navigation**: Easy switching between days
- **Color Coding**: Priority levels (HIGH=red, MEDIUM=orange, LOW=green)
- **JSON Export**: Download for offline access
- **Real-time Display**: Shows results as soon as generated

---

## 📚 How to Demo (5 Minutes)

1. **Setup (1 min)**: Open the app
2. **Input (1 min)**: Enter sample exam data
3. **Generation (1 min)**: Click generate, show the loading
4. **Results (2 min)**: Walk through:
   - Overall strategy
   - Daily breakdown
   - Revision schedule
   - Export feature

---

## 🚀 Future Enhancements

- [ ] User accounts and study progress tracking
- [ ] Mobile app version
- [ ] Integration with calendar apps
- [ ] Difficulty level selection per topic
- [ ] Multi-language support
- [ ] PDF export
- [ ] Collaboration features

---

## 📄 Files Reference

| File | Purpose |
|------|---------|
| `models.py` | Pydantic data models |
| `ai_agent.py` | OpenRouter API integration |
| `main.py` | FastAPI endpoints |
| `index.html` | Web UI |
| `style.css` | Styling |
| `script.js` | Frontend logic |

---

## 💡 Tips for Best Results

1. **Be Specific**: More detailed topic names → better plans
   - ✅ "Linear Search & Binary Search"
   - ❌ "Searching"

2. **Realistic Timeframes**: 
   - ✅ 21 days for 8 topics
   - ❌ 2 days for comprehensive DSA

3. **Matching Hours**: Set realistic study hours
   - ✅ 6 hours/day
   - ❌ 16 hours/day (unsustainable)

---

## 📞 Need Help?

1. Check `.env` file for API key
2. Ensure backend is running
3. Check browser console for errors (F12)
4. Test API directly: http://localhost:8000/api/health

---

## 🎓 What You're Learning

✅ **API Integration**: Working with external LLM APIs  
✅ **Pydantic**: Structured data validation  
✅ **FastAPI**: Modern Python web framework  
✅ **Frontend**: HTML/CSS/JavaScript integration  
✅ **Full Stack**: End-to-end application development  

---

Made with ❤️ for students who want to study smarter, not harder.
