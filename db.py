from pymongo import MongoClient

conn = MongoClient("mongodb+srv://Kajalyadav:Kajal%401234@firstproject.g2hxyc1.mongodb.net/")

db = conn.TODO_List                           #database name
collection = db.todo_list                     #collection name