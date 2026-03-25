"""AI Agent that generates study plans using OpenRouter"""
import os
import json
import requests
from dotenv import load_dotenv
from models import StudyPlan, StudyPlanRequest

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

# Check if API key is set
if not OPENROUTER_API_KEY:
    raise ValueError("❌ OPENROUTER_API_KEY is not set in .env file. Please add your API key from https://openrouter.ai")

# Using free model: Meta Llama 3 8B (tested and working)
# Alternative working model: openai/gpt-3.5-turbo
MODEL = "meta-llama/llama-3-8b-instruct"


def generate_study_plan(request: StudyPlanRequest) -> StudyPlan:
    """
    Generate a structured study plan using OpenRouter LLM
    
    Args:
        request: StudyPlanRequest containing topics, days, etc.
    
    Returns:
        StudyPlan: Validated structured study plan
    """
    
    # Create a detailed prompt for the AI
    prompt = f"""You are an expert educational consultant. Create a detailed study plan.

EXAM: {request.exam_name}
DAYS AVAILABLE: {request.days_available} days
HOURS PER DAY: {request.daily_hours} hours
TOPICS TO COVER: {', '.join(request.topics)}

Generate a complete study plan as JSON following this exact structure:
{{
    "title": "string - descriptive title",
    "total_days": {request.days_available},
    "total_topics": {len(request.topics)},
    "overall_strategy": "2-3 sentences on the preparation strategy",
    "daily_plans": [
        {{
            "day": 1,
            "date": "Day 1",
            "topics": ["topic1", "topic2"],
            "time_allocation": {{"topic1": 120, "topic2": 60}},
            "revision_topics": [],
            "total_hours": 3,
            "priority": "HIGH"
        }}
    ],
    "revision_schedule": {{"Week 1": ["topic1"], "Week 2": ["topic1", "topic2"]}},
    "key_milestones": ["50% syllabus by Day X", "80% by Day Y"],
    "resources_suggested": ["resource1", "resource2"]
}}

Requirements:
- Distribute topics across {request.days_available} days efficiently
- Include revision days
- Prioritize high-difficulty topics
- Total study hours per day ≤ {request.daily_hours}
- Make it realistic and achievable
- Return ONLY valid JSON, no markdown or extra text"""

    # Call OpenRouter API
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
    }
    
    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.7,
        "max_tokens": 4000,
    }
    
    try:
        response = requests.post(OPENROUTER_URL, headers=headers, json=payload, timeout=30)
        
        # Better error handling
        if response.status_code == 404:
            raise Exception(f"❌ API Error 404: Check your API key validity at https://openrouter.ai/account/credits. Model '{MODEL}' might not be available free.")
        elif response.status_code == 401:
            raise Exception(f"❌ API Error 401: Invalid or expired API key. Get a new one from https://openrouter.ai")
        elif response.status_code == 429:
            raise Exception(f"⏱️ Rate limited: Too many requests. Please try again in a moment.")
        
        response.raise_for_status()
        
        result = response.json()
        ai_response = result["choices"][0]["message"]["content"]
        
        # Debug: Log the AI response to see what we're getting
        print(f"🔍 AI Response received: {ai_response[:200]}...")
        
        # Parse JSON from AI response - handle cases where response might have extra text
        # Try to extract JSON from markdown code blocks if present
        if "```json" in ai_response:
            json_start = ai_response.find("```json") + 7
            json_end = ai_response.find("```", json_start)
            plan_data = json.loads(ai_response[json_start:json_end].strip())
        elif "```" in ai_response:
            json_start = ai_response.find("```") + 3
            json_end = ai_response.find("```", json_start)
            plan_data = json.loads(ai_response[json_start:json_end].strip())
        else:
            # Try to find JSON by looking for opening and closing braces
            json_start = ai_response.find("{")
            json_end = ai_response.rfind("}") + 1
            if json_start != -1 and json_end > json_start:
                plan_data = json.loads(ai_response[json_start:json_end])
            else:
                raise ValueError(f"No valid JSON found in response: {ai_response[:500]}")
        
        # Validate using Pydantic model
        study_plan = StudyPlan(**plan_data)
        return study_plan
        
    except requests.exceptions.RequestException as e:
        raise Exception(f"🌐 API Error: {str(e)}")
    except json.JSONDecodeError as e:
        raise Exception(f"Failed to parse AI response as JSON: {str(e)}. Response was: {ai_response[:500] if 'ai_response' in locals() else 'No response'}")
    except ValueError as e:
        raise Exception(f"Invalid response format: {str(e)}")
    except Exception as e:
        raise Exception(f"Error generating study plan: {str(e)}")
