def get_study_tips(subjects, daily_hours):
    tips = ["Use Pomodoro Technique: 25 min study + 5 min break",
            "Study your toughest subject first when energy is high",
            "Revise what you studied yesterday before new topics",
            "Take short breaks between subjects",
            "Stay consistent — even small daily progress compounds"]
    if daily_hours >= 5:
        tips.append("Split long study sessions into 2 parts with a break")
    return tips