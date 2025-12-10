from fastapi import FastAPI,HTTPException
from model import Task
from db import collection
from bson import ObjectId
from datetime import datetime

app = FastAPI()


def serialization(task) -> dict:
    return {
        "ID" : str(task['_id']),
        "Title": task['Title'],
        "Description" : task.get('Description'),
        "Status" : task['Status'],
        "Due_date" : str(task.get('due_date'))

    }


@app.get("/tasks/mark_overdue")
def mark_overdue_tasks():
    today = datetime.now()
    
    res = collection.update_many(
        {
            "due_date": {"$lt": today},
            "status": {"$in": ["pending", "in progress"]}
        },
        {"$set": {"status": "Expired"}}
    )
    
    return {"message": f"{res.modified_count} task(s) marked as expired"}

@app.post("/tasks")
def create_task(task:Task):
    new_task = dict(task)
    if new_task.get("due_date"):
        new_task["due_date"] = datetime.combine(new_task["due_date"], datetime.min.time())
    res = collection.insert_one(new_task)
    return {"ID": str(res.inserted_id)}

@app.get("/tasks")
def get_all_task():
    tasks = [serialization(t) for t in collection.find()]
    return tasks

@app.get("/tasks/{id}")
def get_task(id:str):
    task = collection.find_one({"_id":ObjectId(id)})
    if not task:
        raise HTTPException(status_code=404,detail="Task not found")
    return serialization(task)


@app.put("/tasks/{id}")
def update_task(id:str, task:Task):
    updated_task = dict(task)
    if updated_task.get("due_date"):
        updated_task["due_date"] = datetime.combine(updated_task["due_date"], datetime.min.time())
    
    res = collection.update_one({"_id":ObjectId(id)},{"$set" : updated_task})


    if res.modified_count == 0:
        raise HTTPException(status_code=404, detail="Task not found or no changes made")
    return {"message" : "Task updated successfully"}

@app.delete("/task/{id}")
def delete_task(id:str):
    res = collection.delete_one({"_id":ObjectId(id)})
    if res.deleted_count == 0:
        raise HTTPException(status_code=404,detail="Task not found" )
    return {"message" : "Task deleted sucessfully"}


# @app.delete("/task/completed")
# def delete_completed_task():
#     res = collection.delete_many({"status": {"$regex": "^completed$" , "$options" : "i"}})
#     return {"message" : f"{res.deleted_count} completed task(s) deleted sucessfull"}

@app.delete("/tasks/completed")
def delete_completed_tasks():
    res = collection.delete_many({"Status": {"$regex": "^completed$", "$options": "i"}})
    return {"message": f"{res.deleted_count} completed task(s) deleted successfully"}

