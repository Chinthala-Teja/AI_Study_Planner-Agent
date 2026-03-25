// API Configuration
const API_BASE_URL = "http://localhost:8000";

// Form handling
document.getElementById("planForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    
    // Get form data
    const examName = document.getElementById("examName").value.trim();
    const daysAvailable = parseInt(document.getElementById("daysAvailable").value);
    const hoursPerDay = parseInt(document.getElementById("hoursPerDay").value);
    const topicsText = document.getElementById("topics").value.trim();
    
    // Parse topics
    const topics = topicsText
        .split("\n")
        .map(t => t.trim())
        .filter(t => t.length > 0);
    
    // Validate
    if (topics.length === 0) {
        showError("Please enter at least one topic");
        return;
    }
    
    // Show loading state
    showLoading();
    
    try {
        // Make API call
        const response = await fetch(`${API_BASE_URL}/api/generate-plan`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({
                topics: topics,
                days_available: daysAvailable,
                exam_name: examName,
                daily_hours: hoursPerDay,
            }),
        });
        
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || "Failed to generate study plan");
        }
        
        const studyPlan = await response.json();
        
        // Display the plan
        displayStudyPlan(studyPlan);
        
    } catch (error) {
        showError(error.message);
    }
});

function showLoading() {
    document.getElementById("outputSection").classList.add("hidden");
    document.getElementById("errorSection").classList.add("hidden");
    document.getElementById("loading").classList.remove("hidden");
}

function showError(message) {
    document.getElementById("loading").classList.add("hidden");
    document.getElementById("outputSection").classList.add("hidden");
    document.getElementById("errorSection").classList.remove("hidden");
    document.getElementById("errorMessage").textContent = message;
}

function displayStudyPlan(plan) {
    document.getElementById("loading").classList.add("hidden");
    
    // Populate summary
    document.getElementById("planTitle").textContent = plan.title;
    document.getElementById("planStrategy").textContent = plan.overall_strategy;
    document.getElementById("totalDays").textContent = plan.total_days;
    document.getElementById("totalTopics").textContent = plan.total_topics;
    document.getElementById("avgHoursPerDay").textContent = 
        (plan.daily_plans.reduce((sum, day) => sum + day.total_hours, 0) / plan.total_days).toFixed(1);
    
    // Populate milestones
    const milestonesList = document.getElementById("milestonesList");
    milestonesList.innerHTML = "";
    plan.key_milestones.forEach(milestone => {
        const li = document.createElement("li");
        li.textContent = milestone;
        milestonesList.appendChild(li);
    });
    
    // Create tabs for daily plans
    const tabsHeader = document.getElementById("tabsHeader");
    const dailyPlansContent = document.getElementById("dailyPlansContent");
    tabsHeader.innerHTML = "";
    dailyPlansContent.innerHTML = "";
    
    plan.daily_plans.forEach((day, index) => {
        // Create tab
        const tab = document.createElement("button");
        tab.className = "tab" + (index === 0 ? " active" : "");
        tab.textContent = `Day ${day.day}`;
        tab.onclick = () => switchTab(index);
        tabsHeader.appendChild(tab);
        
        // Create day plan content
        const dayDiv = document.createElement("div");
        dayDiv.className = "day-plan" + (index === 0 ? " active" : "");
        
        const timeAllocationList = Object.entries(day.time_allocation)
            .map(([topic, minutes]) => `${topic}: ${minutes} mins`)
            .join(", ");
        
        const revisionTopics = day.revision_topics.length > 0
            ? day.revision_topics.join(", ")
            : "None";
        
        dayDiv.innerHTML = `
            <h4>Day ${day.day} - ${day.date}</h4>
            <div class="day-info">
                <div class="info-item">
                    <strong>Priority</strong>
                    <span class="priority-${day.priority.toLowerCase()}">${day.priority}</span>
                </div>
                <div class="info-item">
                    <strong>Total Hours</strong>
                    ${day.total_hours} hours
                </div>
                <div class="info-item">
                    <strong>Time Allocation</strong>
                    ${timeAllocationList}
                </div>
            </div>
            <div class="day-topics">
                <h5>📚 Topics to Study:</h5>
                ${day.topics.map(t => `<div class="topic-item">${t}</div>`).join("")}
            </div>
            <div class="day-topics" style="margin-top: 15px;">
                <h5>🔄 Revision Topics:</h5>
                <p>${revisionTopics}</p>
            </div>
        `;
        
        dailyPlansContent.appendChild(dayDiv);
    });
    
    // Populate revision schedule
    const revisionSchedule = document.getElementById("revisionSchedule");
    revisionSchedule.innerHTML = "";
    Object.entries(plan.revision_schedule).forEach(([period, topics]) => {
        const div = document.createElement("div");
        div.className = "revision-item";
        div.innerHTML = `<strong>${period}:</strong> ${topics.join(", ")}`;
        revisionSchedule.appendChild(div);
    });
    
    // Populate resources
    const resourcesList = document.getElementById("resourcesList");
    resourcesList.innerHTML = "";
    plan.resources_suggested.forEach(resource => {
        const li = document.createElement("li");
        li.textContent = resource;
        resourcesList.appendChild(li);
    });
    
    // Download button
    document.getElementById("downloadBtn").onclick = () => downloadPlan(plan);
    
    // Show output section
    document.getElementById("outputSection").classList.remove("hidden");
}

function switchTab(index) {
    // Update tabs
    document.querySelectorAll(".tab").forEach((tab, i) => {
        tab.classList.toggle("active", i === index);
    });
    
    // Update day plans
    document.querySelectorAll(".day-plan").forEach((plan, i) => {
        plan.classList.toggle("active", i === index);
    });
}

function downloadPlan(plan) {
    const dataStr = JSON.stringify(plan, null, 2);
    const dataBlob = new Blob([dataStr], { type: "application/json" });
    const url = URL.createObjectURL(dataBlob);
    const link = document.createElement("a");
    link.href = url;
    link.download = `study_plan_${plan.title.replace(/\s+/g, "_")}.json`;
    link.click();
}
