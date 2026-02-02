# app.py - Flask backend for the Agentic AI Orchestrator prototype
from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import json
from datetime import datetime, timedelta
import random

app = Flask(__name__)
CORS(app)

# Mock data storage
mock_db = {
    "candidates": {},
    "hiring_managers": {},
    "interviews": {},
    "events": [],
    "current_stage": "start"
}

# Initialize with sample data
def init_mock_data():
    # Candidate Priya Sharma
    mock_db["candidates"]["priya_sharma"] = {
        "id": "CAND001",
        "name": "Priya Sharma",
        "role": "Senior Software Engineer - Payments Platform",
        "location": "Ho Chi Minh City, Vietnam",
        "timezone": "ICT",
        "stage": "technical_interview_scheduled",
        "status": "active",
        "sla_deadline": "2026-01-31 23:59:59",
        "urgency": "high",
        "preferences": {
            "morning_slots": True,
            "preferred_times": ["10:00-12:00 IST", "11:00-13:00 IST"]
        }
    }
    
    # Hiring Managers
    mock_db["hiring_managers"]["michael_tan"] = {
        "id": "HM001",
        "name": "Michael Tan",
        "role": "Engineering Manager",
        "location": "Singapore",
        "timezone": "SGT",
        "last_interview_date": "2025-07-15",
        "interview_count": 8,
        "feedback_delay_avg": 36,
        "rustiness_score": 7.2,
        "current_interview": "priya_sharma_tech1"
    }
    
    mock_db["hiring_managers"]["sarah_chen"] = {
        "id": "HM002",
        "name": "Sarah Chen",
        "role": "Engineering Manager",
        "location": "Singapore",
        "timezone": "SGT",
        "calendar_status": "busy"
    }
    
    mock_db["hiring_managers"]["david_tan"] = {
        "id": "HM003",
        "name": "David Tan",
        "role": "Tech Lead",
        "location": "Jakarta",
        "timezone": "WIB",
        "calendar_status": "available"
    }
    
    # Interviews
    mock_db["interviews"]["priya_sharma_tech1"] = {
        "id": "INT001",
        "candidate": "priya_sharma",
        "hiring_managers": ["michael_tan", "david_tan"],
        "type": "Technical Round 1",
        "scheduled_time": "2026-01-30 10:30:00",
        "duration": 90,
        "status": "scheduled",
        "feedback_status": "pending"
    }

    # Initialize with a starting event
    mock_db["events"] = [{
        "timestamp": datetime.now().isoformat(),
        "source": "System",
        "event_type": "initialization",
        "message": "Agentic Orchestrator MVP initialized with sample data",
        "details": {
            "candidate": "Priya Sharma",
            "role": "Senior Software Engineer",
            "hm": "Michael Tan"
        }
    }]

init_mock_data()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/current-state')
def get_current_state():
    return jsonify({
        "stage": mock_db["current_stage"],
        "candidate": mock_db["candidates"]["priya_sharma"],
        "hiring_manager": mock_db["hiring_managers"]["michael_tan"],
        "interview": mock_db["interviews"]["priya_sharma_tech1"]
    })

@app.route('/api/trigger-stage/<stage_name>')
def trigger_stage(stage_name):
    mock_db["current_stage"] = stage_name
    
    # Create a descriptive message based on the stage
    stage_messages = {
        "candidate_screening": "SmartRecruiters webhook received: Candidate Priya Sharma passed screening",
        "agent_e_availability": "Agent E analyzing calendars across 3 timezones (IST, SGT, WIB)",
        "agent_e_scoring": "Agent E scored 8 overlapping slots with intelligent trade-off reasoning",
        "whatsapp_candidate": "WhatsApp message sent to candidate with 3 personalized time slots",
        "candidate_response": "Candidate responded in 16 minutes with preferred time slot selection",
        "agent_c_detection": "Agent C detected HM rustiness (6.5 months since last interview)",
        "email_hm_kit": "Interview kit email sent to HM with role-specific questions & rubric",
        "slack_hm_nudge": "Slack DM sent to HM with interactive pre-interview checklist",
        "slack_recruiter": "Slack notification sent to recruiter with scheduling intelligence insights",
        "agent_c_feedback": "Agent C triggered post-interview feedback nudge with escalation logic",
        "complete": "Journey complete: All systems coordinated successfully"
    }
    
    # Add event to log
    event = {
        "timestamp": datetime.now().isoformat(),
        "source": "Agentic Orchestrator",
        "event_type": stage_name,
        "message": stage_messages.get(stage_name, f"Stage {stage_name} processed"),
        "details": {
            "stage": stage_name,
            "candidate": "Priya Sharma",
            "time": datetime.now().strftime("%H:%M:%S")
        }
    }
    mock_db["events"].append(event)
    
    return jsonify({
        "success": True,
        "new_stage": stage_name,
        "event": event
    })

@app.route('/api/agent-e/scheduling')
def agent_e_scheduling():
    # Simulate Agent E scheduling intelligence
    available_slots = [
        {
            "id": "slot_a",
            "time": "2026-01-30 10:30:00",
            "display": "Wed, Jan 30 - 10:30 AM IST",
            "score": 1.14,
            "candidate_confidence": 75,
            "interviewer_avg_confidence": 77.5,
            "timezone_alignment": "optimal",
            "reasoning": "Optimizes for candidate convenience (morning preference) while maintaining strong interviewer availability"
        },
        {
            "id": "slot_b",
            "time": "2026-01-31 11:00:00",
            "display": "Thu, Jan 31 - 11:00 AM IST",
            "score": 1.125,
            "candidate_confidence": 70,
            "interviewer_avg_confidence": 82.5,
            "timezone_alignment": "good",
            "reasoning": "Good candidate fit with confirmed interviewer availability"
        },
        {
            "id": "slot_c",
            "time": "2026-02-01 16:30:00",
            "display": "Fri, Feb 1 - 4:30 PM IST",
            "score": 0.90,
            "candidate_confidence": 45,
            "interviewer_avg_confidence": 82.5,
            "timezone_alignment": "fair",
            "reasoning": "Evening slot with lower candidate acceptance probability"
        }
    ]
    
    return jsonify({
        "agent": "Agent E - Scheduling Orchestrator",
        "candidate": mock_db["candidates"]["priya_sharma"]["name"],
        "urgency": "High (48h until SLA breach)",
        "slots": available_slots,
        "recommendation": available_slots[0],
        "timezone_calculation": {
            "ist": "10:30 AM",
            "sgt": "12:30 PM",
            "wib": "12:30 PM"
        }
    })

@app.route('/api/agent-c/enablement')
def agent_c_enablement():
    # Simulate Agent C hiring manager enablement
    hm_data = mock_db["hiring_managers"]["michael_tan"]
    
    rustiness_analysis = {
        "last_interview": hm_data["last_interview_date"],
        "gap_months": 6.5,
        "interview_frequency": "0.67/month (below team average: 1.2)",
        "feedback_delay": f"{hm_data['feedback_delay_avg']} hours (above team average: 24)",
        "rustiness_score": hm_data["rustiness_score"],
        "risk_level": "HIGH",
        "interventions": [
            "Send interview refresher 48h before interview",
            "Provide role-specific question bank",
            "Include evaluation rubric with clear criteria",
            "Offer optional 15-min prep call with TA team",
            "Set feedback reminder for same-day submission"
        ]
    }
    
    return jsonify({
        "agent": "Agent C - HM Enablement & Behavioral Nudging",
        "hiring_manager": hm_data["name"],
        "analysis": rustiness_analysis,
        "cultural_context": "Singapore (direct communication preferred)",
        "nudges_scheduled": [
            {"time": "-48h", "type": "Interview kit delivery", "channel": "Email"},
            {"time": "-24h", "type": "Pre-interview nudge", "channel": "Slack DM"},
            {"time": "+30min", "type": "Feedback nudge", "channel": "Slack DM"},
            {"time": "+3.5h", "type": "Gentle reminder", "channel": "Slack DM"}
        ]
    })

@app.route('/api/simulate-message/<channel>/<recipient>')
def simulate_message(channel, recipient):
    messages = {
        "whatsapp": {
            "candidate": {
                "from": "Grab Talent Team",
                "timestamp": "2026-01-29 18:00 IST",
                "message": """Hi Priya!

Great news - you've passed the initial screening!

We'd like to schedule your technical interview with our engineering team.

Please select your preferred time slot:

A) Wed, Jan 30 - 10:30 AM IST (Tomorrow)
   With: Sarah Chen (Eng Manager) & David Tan (Tech Lead)
   Duration: 90 minutes
   ★ Best match for your schedule

B) Thu, Jan 31 - 11:00 AM IST
   With: Sarah Chen & David Tan
   Duration: 90 minutes

C) Fri, Feb 1 - 4:30 PM IST
   With: Sarah Chen & David Tan
   Duration: 90 minutes

Reply with A, B, or C, or let us know if none of these work!

We'll send you interview prep materials once confirmed.""",
                "response": "A - Tomorrow 10:30 AM works great!",
                "response_time": "16 minutes"
            }
        },
        "slack": {
            "recruiter": {
                "channel": "#ta-scheduling",
                "timestamp": "2026-01-29 18:16 IST",
                "message": """🤖 Agent E - Scheduling Success

✅ Interview scheduled for *Priya Sharma*

📋 Details:
• Role: Senior Software Engineer
• Interview: Technical Round 1
• Date: Wed, Jan 30 - 10:30 AM IST
• Interviewers: Sarah Chen, David Tan
• Candidate response time: 16 minutes

🧠 Scheduling Intelligence:
• Slot score: 1.14/2.0 (excellent match)
• Candidate confidence: 75% (morning preference)
• Interviewer avg confidence: 77.5%
• SLA status: Scheduled with 42h buffer

⚖️ Trade-offs:
• Prioritized candidate convenience (Round 1 strategy)
• Both interviewers confirmed available
• Optimal timezone alignment (IST/SGT/WIB)

🔜 Next Actions (Automated):
• Interview kit sent to Sarah & David
• Prep materials sent to Priya
• Calendar invites created
• Reminder set for 24h before"""
            },
            "hiring_manager": {
                "channel": "Direct Message",
                "timestamp": "2026-01-29 12:30 SGT",
                "message": """Hi Michael! 👋

Quick reminder: Your interview with Priya Sharma is tomorrow at 12:30 PM SGT.

Have you had a chance to review the interview kit?
[✅ Yes, I'm all set]  [📋 Not yet, but I will]  [❓ I have questions]

📋 Quick Prep Checklist (5 min):
• Skim Priya's GitHub (focus on payment-related projects)
• Review the 12 suggested questions
• Bookmark the evaluation rubric for note-taking

🎯 Key Focus Areas for This Role:
• Payment system design (idempotency, retries, consistency)
• Production debugging experience
• Security mindset (PCI-DSS, fraud prevention)

Good luck tomorrow! 🍀

P.S. Feedback submission reminder will be sent right after the interview."""
            }
        },
        "email": {
            "hiring_manager": {
                "subject": "Interview Kit Ready: Priya Sharma - Senior Software Engineer (Wed, Jan 30)",
                "to": "michael.tan@grab.com",
                "timestamp": "2026-01-28 09:00 SGT",
                "body": """Hi Michael,

Your technical interview is coming up in 48 hours. Here's everything you need:

📅 Wednesday, January 30, 2026 | 12:30 PM - 2:00 PM SGT

👤 Candidate: Priya Sharma
📍 Location: Ho Chi Minh City, Vietnam
🎯 Role: Senior Software Engineer - Payments Platform

📁 INTERVIEW KIT (Attached):
• Candidate Profile (Resume, portfolio, GitHub)
• Screening notes (strong backend experience, 6 years in fintech)
• 12 Suggested Interview Questions (technical, behavioral, cultural)
• Evaluation Rubric (Strong Hire / Hire / No Hire criteria)

🔄 INTERVIEW REFRESHER
It's been a while since your last interview (6 months). Here are some quick tips:
• Review the candidate's GitHub before the interview (5 min)
• Prepare 2-3 follow-up questions for each technical topic
• Take notes during the interview (use the rubric as a guide)
• Leave 10 minutes at the end for candidate questions
• Submit feedback within 24 hours while details are fresh

🎯 What Makes a Strong Hire for This Role:
• Deep understanding of payment systems and idempotency
• Experience with high-throughput, low-latency systems
• Strong debugging skills (production incidents)
• Collaborative mindset (works well with distributed teams)
• Security-first thinking (PCI-DSS, fraud prevention)

📞 OPTIONAL: 15-Minute Prep Call
If you'd like to discuss the interview approach:
[📅 Book Prep Call]

Best regards,
Grab Talent Acquisition Team
Powered by Agent C - HM Enablement Intelligence"""
            }
        }
    }
    
    return jsonify({
        "channel": channel,
        "recipient": recipient,
        "message": messages.get(channel, {}).get(recipient, {})
    })

@app.route('/api/smartrecruiters/event', methods=['POST'])
def smartrecruiters_webhook():
    # Simulate ATS webhook integration
    data = request.json
    event_type = data.get("event_type", "unknown")
    
    # Create descriptive message based on event type
    event_messages = {
        "application_created": "New application received for Senior Software Engineer role",
        "screening_passed": "Candidate Priya Sharma passed initial screening",
        "interview_scheduled": "Technical interview scheduled for January 30, 10:30 AM IST",
        "feedback_submitted": "Hiring manager submitted interview feedback"
    }
    
    event = {
        "timestamp": datetime.now().isoformat(),
        "source": "SmartRecruiters",
        "event_type": event_type,
        "message": event_messages.get(event_type, f"ATS event: {event_type}"),
        "data": data
    }
    
    mock_db["events"].append(event)
    
    # Trigger appropriate agent based on event
    if event_type == "interview_scheduled":
        mock_db["current_stage"] = "agent_c_enablement_triggered"
    elif event_type == "screening_passed":
        mock_db["current_stage"] = "agent_e_scheduling_triggered"
    
    return jsonify({
        "status": "webhook_processed",
        "event": event_type,
        "orchestrator_action": mock_db["current_stage"],
        "message": event["message"]
    })

@app.route('/api/events')
def get_events():
    return jsonify({
        "events": mock_db["events"],
        "total": len(mock_db["events"])
    })

if __name__ == '__main__':
    app.run(debug=True, port=5006)
