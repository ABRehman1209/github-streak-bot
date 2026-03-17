import os
import json
import datetime

STREAK_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "streak_state.json")

def load_state():
    if not os.path.exists(STREAK_FILE):
        return {
            "current_streak": 0,
            "longest_streak": 0,
            "last_contribution": None,
            "user_timezone": "UTC",
            "user_skill_level": "intermediate",
            "github_username": "",
            "todays_status": "unknown"
        }
    with open(STREAK_FILE, "r") as f:
        return json.load(f)

def save_state(state):
    with open(STREAK_FILE, "w") as f:
        json.dump(state, f, indent=2)

def update_streak(contributed=True):
    state = load_state()
    today = datetime.date.today().isoformat()
    
    if contributed:
        if state["last_contribution"] == today:
            # Already contributed today
            pass
        else:
            # New contribution
            state["current_streak"] += 1
            state["last_contribution"] = today
            if state["current_streak"] > state["longest_streak"]:
                state["longest_streak"] = state["current_streak"]
            state["todays_status"] = "contributed"
    else:
        # Check if missed yesterday
        yesterday = (datetime.date.today() - datetime.timedelta(days=1)).isoformat()
        if state["last_contribution"] != yesterday and state["last_contribution"] != today:
            state["current_streak"] = 0
            state["todays_status"] = "not_yet"
            
    save_state(state)
    return state
