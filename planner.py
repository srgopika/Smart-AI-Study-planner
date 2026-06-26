import random
from datetime import datetime, timedelta
def generate_study_plan(subjects, priorities, days_left, daily_hours):
    plan = {}
    current_date = datetime.today().date()
    day_names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    weights = {sub: 3 if priorities.get(sub)=="High" else 2 if priorities.get(sub)=="Medium" else 1 for sub in subjects}
    total_weight = sum(weights.values())
    base_hours = {sub: max(1, round((weights[sub] / total_weight) * daily_hours * 0.9)) for sub in subjects}
    for i in range(min(14, days_left)):
        day_name = day_names[i % 7]
        date_str = (current_date + timedelta(days=i)).strftime("%b %d")
        full_day = f"{day_name} ({date_str})"
        tasks = []
        remaining_hours = daily_hours
        sorted_subjects = sorted(subjects, key=lambda x: weights[x], reverse=True)
        random.shuffle(sorted_subjects)
        for sub in sorted_subjects:
            if remaining_hours <= 0:
                break
            hours = min(base_hours[sub], remaining_hours)
            if weights[sub] == 3 and remaining_hours >= 2:
                hours = min(hours + 1, remaining_hours)
            if hours >= 1:
                tasks.append(f"{sub} ({hours}h)")
                remaining_hours -= hours
        if remaining_hours >= 1:
            if random.random() > 0.5:
                tasks.append(f"Revision / Previous Topics ({remaining_hours}h)")
            else:
                high_pri = [s for s in subjects if weights[s] == 3]
                if high_pri and remaining_hours >= 1:
                    sub = random.choice(high_pri)
                    tasks.append(f"{sub} (Extra {remaining_hours}h)")
                else:
                    tasks.append(f"Revision ({remaining_hours}h)")
        plan[full_day] = tasks
    return plan