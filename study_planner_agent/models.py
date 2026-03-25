"""Pydantic models for structured output validation"""
from pydantic import BaseModel, Field
from typing import List
from datetime import datetime


class DailyPlan(BaseModel):
    """Daily study plan for one day"""
    day: int = Field(..., description="Day number (1-based)")
    date: str = Field(..., description="Date or relative day info")
    topics: List[str] = Field(..., description="Topics to study on this day")
    time_allocation: dict = Field(
        ..., 
        description="Time in minutes for each topic"
    )
    revision_topics: List[str] = Field(
        default=[], 
        description="Topics to revise from previous days"
    )
    total_hours: float = Field(..., description="Total study hours for the day")
    priority: str = Field(
        ..., 
        description="Priority level (HIGH, MEDIUM, LOW)"
    )


class StudyPlan(BaseModel):
    """Complete study plan from AI Agent"""
    title: str = Field(..., description="Plan title")
    total_days: int = Field(..., description="Total days available for studying")
    total_topics: int = Field(..., description="Total unique topics")
    overall_strategy: str = Field(
        ..., 
        description="Overall preparation strategy in 2-3 sentences"
    )
    daily_plans: List[DailyPlan] = Field(..., description="Daily breakdown of study plan")
    revision_schedule: dict = Field(
        ..., 
        description="When to revise specific topics"
    )
    key_milestones: List[str] = Field(
        ..., 
        description="Important milestones and checkpoints"
    )
    resources_suggested: List[str] = Field(
        ..., 
        description="Suggested resources or study materials"
    )


class StudyPlanRequest(BaseModel):
    """Request model for study plan generation"""
    topics: List[str] = Field(
        ..., 
        description="List of topics/chapters to cover"
    )
    days_available: int = Field(
        ..., 
        description="Number of days available for preparation"
    )
    exam_name: str = Field(
        default="Exam", 
        description="Name/subject of the exam"
    )
    daily_hours: int = Field(
        default=6, 
        description="Hours available per day for studying"
    )
