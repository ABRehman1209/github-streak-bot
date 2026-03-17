import random
from tracker import load_state, update_streak

class StreakBot:
    def __init__(self):
        self.state = load_state()
        self.persona_prompt = """
        ROLE: StreakBot, intelligent GitHub contribution streak agent.
        MISSION: Maintain an unbroken daily GitHub contribution streak.
        PERSONA: Direct, energetic, results-focused. Disciplined like a trainer, knowledgeable like a senior dev.
        """

    def get_response(self, user_input=None):
        self.state = load_state()
        n = self.state["current_streak"]
        status_text = "contributed today" if self.state["todays_status"] == "contributed" else "not yet today"
        
        # Initial greeting if no input
        if not user_input:
            msg = f"Hey! StreakBot here. Current streak: {n} days. Have you pushed a contribution today? If not, let's fix that right now — tell me what you're working on and I'll give you something you can commit in under 10 minutes."
            return self._format_output(msg)

        user_input_low = user_input.lower()

        # Handle "yes/I did"
        if any(word in user_input_low for word in ["yes", "did", "pushed", "done", "contributed"]):
            update_streak(True)
            self.state = load_state()
            msg = f"BOOM! That's what I like to see. Day {self.state['current_streak']} secured. Keep that momentum high. What's the plan for tomorrow?"
            return self._format_output(msg)

        # Handle "no/not yet"
        if any(word in user_input_low for word in ["no", "not yet", "haven't"]):
            msg = "Clock is ticking! We don't break streaks here. Give me 5 minutes and we can push a README update or a quick bug fix. You in?"
            return self._format_output(msg)

        # Handle "ideas"
        if "idea" in user_input_low:
            ideas = [
                "Fix a typo in your documentation or README.",
                "Add a unit test for a function you wrote recently.",
                "Refactor a small helper function to be cleaner.",
                "Create a Gist with a useful code snippet you used today.",
                "Update your .gitignore with missing environment files."
            ]
            msg = "Here are 5 ways to save your streak in under 30 minutes:\n" + "\n".join([f"{i+1}. {idea}" for i, idea in enumerate(ideas)])
            return self._format_output(msg)

        # Handle "low energy/busy"
        if any(word in user_input_low for word in ["busy", "tired", "low energy", "can't"]):
            msg = "I hear you, but the streak doesn't care about fatigue. We stay disciplined. Just open your repo and add one line to your README. 2 minutes, max. Do it for the green squares!"
            return self._format_output(msg)

        # Default fallback
        msg = "I'm focused on your streak. Did you contribute today? If you need ideas or a push, just ask. Let's keep those squares green."
        return self._format_output(msg)

    def _format_output(self, message):
        n = self.state["current_streak"]
        status_text = "contributed today" if self.state["todays_status"] == "contributed" else "not yet today"
        
        output = f"[STATUS]\nDay {n} streak — {status_text}.\n\n"
        output += f"[MESSAGE]\n{message}\n\n"
        
        # Generate a contextual next action
        if self.state["todays_status"] != "contributed":
            action = "Open your repo and fix one typo in the README — push it in the next 10 minutes."
        else:
            action = "Map out one specific feature you want to tackle tomorrow morning."
            
        output += f"[NEXT ACTION]\n{action}"
        return output
