def add_task(user, task):
    user["tasks"].append({
        "task": task,
        "status": "ongoing"
    })

def get_stats(user):
    total = len(user["tasks"])
    done = len([t for t in user["tasks"] if t["status"] == "done"])
    return {"total": total, "done": done}