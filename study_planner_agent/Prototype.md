# 🏗️ System Architecture & Data Flow

## Complete Data Flow Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                         USER BROWSER                                │
│                    (http://localhost:8000)                          │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ 1. USER FILLS FORM                                          │   │
│  │    - Exam Name: "Data Structures"                           │   │
│  │    - Days: 21                                               │   │
│  │    - Hours/Day: 6                                           │   │
│  │    - Topics: ["Arrays", "Linked Lists", ...]               │   │
│  └──────────────────┬──────────────────────────────────────────┘   │
│                     │ (index.html + script.js)                      │
│                     │ FormData created                              │
│                     ▼                                               │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ 2. SHOW LOADING STATE                                       │   │
│  │    "AI is creating your study plan..."                      │   │
│  │    (spinner animation)                                      │   │
│  └──────────────────┬──────────────────────────────────────────┘   │
│                     │                                               │
│                     │ Fetch POST request                           │
│                     ▼                                               │
└──────────────────┬────────────────────────────────────────────────┘
                   │ JSON payload: {topics, days_available, ...}
                   │ Content-Type: application/json
                   │
                   ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      FASTAPI BACKEND                                │
│                   (main.py - port 8000)                             │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ 3. RECEIVE REQUEST                                          │   │
│  │    @app.post("/api/generate-plan")                          │   │
│  │    def create_study_plan(request: StudyPlanRequest):        │   │
│  └──────────────────┬──────────────────────────────────────────┘   │
│                     │ (Pydantic validates input)                     │
│                     │ ✅ topics list not empty                      │
│                     │ ✅ days_available >= 1                        │
│                     │ ✅ All types correct                          │
│                     ▼                                               │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ 4. CALL AI AGENT                                            │   │
│  │    generate_study_plan(request)                             │   │
│  │    (ai_agent.py)                                            │   │
│  └──────────────────┬──────────────────────────────────────────┘   │
└────────────────────┬────────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    AI AGENT PROCESSING                              │
│                 (ai_agent.py - OpenRouter)                          │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ 5. CREATE DETAILED PROMPT                                   │   │
│  │    "You are an expert educational consultant..."            │   │
│  │    "EXAM: Data Structures & Algorithms"                     │   │
│  │    "DAYS AVAILABLE: 21"                                     │   │
│  │    "TOPICS: Arrays, Linked Lists, ..."                      │   │
│  │    "Generate JSON with structure: {...}"                    │   │
│  └──────────────────┬──────────────────────────────────────────┘   │
│                     │                                               │
│                     ▼                                               │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ 6. CALL OPENROUTER API                                      │   │
│  │    POST https://openrouter.ai/api/v1/chat/completions       │   │
│  │    Headers:                                                  │   │
│  │      Authorization: Bearer sk-or-v1-YOUR_KEY                │   │
│  │      Content-Type: application/json                         │   │
│  │    Body:                                                    │   │
│  │      model: "meta-llama/llama-3-8b-instruct"                │   │
│  │      messages: [{role: "user", content: prompt}]            │   │
│  │      temperature: 0.7                                       │   │
│  │      max_tokens: 4000                                       │   │
│  │    (Alternative model: "openai/gpt-3.5-turbo")              │   │
│  └──────────────────┬──────────────────────────────────────────┘   │
│                     │ (waits 10-30 seconds for response)            │
│                     │ 📡 Network call to OpenRouter servers         │
│                     ▼                                               │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ 7. RECEIVE AI RESPONSE                                      │   │
│  │    HTTP 200 OK                                              │   │
│  │    {                                                        │   │
│  │      "choices": [{                                          │   │
│  │        "message": {                                         │   │
│  │          "content": "{\"title\": \"...\", ...}"             │   │
│  │        }                                                    │   │
│  │      }]                                                     │   │
│  │    }                                                        │   │
│  └──────────────────┬──────────────────────────────────────────┘   │
│                     │                                               │
│                     ▼                                               │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ 8. PARSE JSON RESPONSE                                      │   │
│  │    Robust parsing with fallbacks:                           │   │
│  │    1. Check for markdown code blocks (```json...```)        │   │
│  │    2. Check for regular code blocks (```...```)             │   │
│  │    3. Find JSON by {} braces                                │   │
│  │    4. Raise error with debug info if all fail               │   │
│  │    ✅ Valid JSON extracted                                  │   │
│  │    ❌ Invalid JSON → detailed error message                 │   │
│  └──────────────────┬──────────────────────────────────────────┘   │
│                     │                                               │
│                     ▼                                               │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ 9. VALIDATE WITH PYDANTIC                                   │   │
│  │    study_plan = StudyPlan(**plan_data)                      │   │
│  │                                                             │   │
│  │    Validations performed:                                  │   │
│  │    ✅ title: str                                           │   │
│  │    ✅ total_days: int (must match input)                   │   │
│  │    ✅ total_topics: int                                    │   │
│  │    ✅ overall_strategy: str                                │   │
│  │    ✅ daily_plans: List[DailyPlan]                         │   │
│  │       ✅ day: int                                          │   │
│  │       ✅ topics: List[str]                                 │   │
│  │       ✅ time_allocation: dict                             │   │
│  │       ✅ priority: str (HIGH/MEDIUM/LOW)                   │   │
│  │    ✅ revision_schedule: dict                              │   │
│  │    ✅ key_milestones: List[str]                            │   │
│  │    ✅ resources_suggested: List[str]                       │   │
│  │                                                             │   │
│  │    If validation fails → ValueError with details           │   │
│  │    If validation passes → StudyPlan object created         │   │
│  └──────────────────┬──────────────────────────────────────────┘   │
│                     │ (StudyPlan object)                            │
│                     ▼                                               │
└──────────────────┬────────────────────────────────────────────────┘
                   │ Return validated StudyPlan
                   │
                   ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      FASTAPI BACKEND CONT.                          │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ 10. RETURN RESPONSE                                         │   │
│  │     HTTP 200                                               │   │
│  │     study_plan.model_dump()                                │   │
│  │     (Auto-converts to JSON dict)                           │   │
│  └──────────────────┬──────────────────────────────────────────┘   │
│                     │ JSON response sent to browser                 │
│                     ▼                                               │
└──────────────────┬────────────────────────────────────────────────┘
                   │
                   │ Fetch response.json()
                   │ Success! (HTTP 200)
                   │
                   ▼
┌─────────────────────────────────────────────────────────────────────┐
│                         USER BROWSER                                │
│                       (script.js)                                   │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ 11. DISPLAY RESULTS                                         │   │
│  │     Hide loading spinner                                    │   │
│  │     Populate:                                               │   │
│  │     - Plan title                                            │   │
│  │     - Overall strategy                                      │   │
│  │     - Stats (days, topics, hours/day)                       │   │
│  │     - Key milestones list                                   │   │
│  │     - Tabbed daily plans                                    │   │
│  │     - Revision schedule                                     │   │
│  │     - Suggested resources                                   │   │
│  └──────────────────┬──────────────────────────────────────────┘   │
│                     │                                               │
│                     ▼                                               │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ 12. USER INTERACTS WITH RESULTS                             │   │
│  │     ✅ Click tabs to view each day                          │   │
│  │     ✅ Click "Download as JSON" button                      │   │
│  │     ✅ View priority colors                                 │   │
│  │     ✅ See time allocations                                 │   │
│  │     ✅ Plan revision strategy                               │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                       │
│  🎉 SUCCESS! Personalized study plan ready to use              │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Class Diagram - Pydantic Models

```
┌────────────────────────────────┐
│   StudyPlanRequest             │
├────────────────────────────────┤
│ + topics: List[str]            │
│ + days_available: int          │
│ + exam_name: str               │
│ + daily_hours: int = 6         │
└────────────────────────────────┘
        ▲
        │ User Input Validation
        │
        ▼
┌────────────────────────────────┐
│   DailyPlan                    │
├────────────────────────────────┤
│ + day: int                     │
│ + date: str                    │
│ + topics: List[str]            │
│ + time_allocation: dict        │
│ + revision_topics: List[str]   │
│ + total_hours: float           │
│ + priority: str                │
│   (HIGH/MEDIUM/LOW)            │
└────────────────────────────────┘
        │
        │ Contains 21-30 instances
        │
        ▼
┌────────────────────────────────┐
│   StudyPlan                    │
├────────────────────────────────┤
│ + title: str                   │
│ + total_days: int              │
│ + total_topics: int            │
│ + overall_strategy: str        │
│ + daily_plans: List[DailyPlan] │
│ + revision_schedule: dict      │
│ + key_milestones: List[str]    │
│ + resources_suggested: List[str]
└────────────────────────────────┘
        │
        │ JSON Serialized
        │
        ▼
    browser.display(StudyPlan)
```

---

## Error Handling Flow

```
Try to Generate Plan
        ↓
   ┌───┴────────────────────────────┐
   │                                │
   ▼                                ▼
API Key Invalid         Input Validation Failed
   │                                │
   └───────────────────┬────────────┘
                       │
                       ▼
            Show Error Message
                       │
                       ▼
         User sees helpful tips:
    - Check .env file
    - Verify API key
    - Check input data
    - Try again button
```

---

## Performance Timeline

```
User clicks "Generate Plan"
0ms   ├─ Frontend validation
10ms  ├─ Show loading spinner
20ms  ├─ POST to /api/generate-plan
50ms  ├─ Backend validates input
100ms ├─ Create prompt
150ms ├─ POST to OpenRouter API
      ├─ ... waiting for AI response ...
      ├─ (varies by server load)
      ├─ (typical: 10-30 seconds)
      │
10-30s├─ Receive JSON from AI
      ├─ Parse JSON
      ├─ Validate with Pydantic (fast: <100ms)
      ├─ Convert to response
      ├─ Send to browser (fast: <10ms)
      └─ Display results (fast: <100ms)
      
Total: ~10-35 seconds from click to results
(Most time spent waiting for AI, not processing)
```

---

## File Dependencies

```
main.py (FastAPI Server)
    │
    ├─ imports: models.py
    │             (StudyPlanRequest, StudyPlan)
    │
    ├─ imports: ai_agent.py
    │             (generate_study_plan function)
    │
    └─ serves: static/index.html
                (+ style.css, script.js)

ai_agent.py (AI Integration)
    │
    └─ imports: models.py
                (StudyPlan, DailyPlan)

static/script.js (Frontend)
    │
    └─ calls: /api/generate-plan (POST)
    └─ calls: /api/health (GET)
    └─ uses: /api to interact with backend
```

---

## Configuration Flow

```
.env file
    ↓
OPENROUTER_API_KEY=sk_free_xxx
    ↓
os.getenv("OPENROUTER_API_KEY")
    ↓
ai_agent.py OPENROUTER_API_KEY
    ↓
headers["Authorization"] = f"Bearer {OPENROUTER_API_KEY}"
    ↓
OpenRouter Servers (Authenticated)
    ↓
✅ Request accepted and processed
```

---

## Success Indicators - What To Check

```
✅ Backend Running
   └─ See: "Uvicorn running on http://127.0.0.1:8000"

✅ Frontend Loads
   └─ See: Beautiful HTML form in browser

✅ Form Submission Works
   └─ See: Loading spinner appears

✅ API Call Succeeds
   └─ See: Plan data displays after 10-30s

✅ All Fields Populated
   └─ See: Title, strategy, tabs, milestones

✅ Download Works
   └─ See: JSON file downloads

✅ Fully Functional
   └─ See: All 6+ checks pass ✅
```

---

## You Now Have:

✅ **Fully working AI Study Planner**  
✅ **Complete system architecture documented**  
✅ **Clear data flow from user to AI and back**  
✅ **Pydantic validation at every step**  
✅ **Professional error handling**  
✅ **Production-ready code**  

🚀 **Ready to deploy and demo!**
