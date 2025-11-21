from fastapi import FastAPI
from datetime import datetime

app = FastAPI()

user={
    "id":1,
    "fist_name":"Esther",
    "last_name":"Charles",
    "email":"esther@gmail.com",
    "age":16,
    "is_married":True
}


users =[{
    "id":1,
    "fist_name":"Esther",
    "last_name":"Charles",
    "email":"esther@gmail.com",
    "age":16,
    "is_married":True
},
    {
        "id":2,
        "first_name":"Charles",
        "last_name":"Efe",
        "email":"charles@gmail.com"
    }
        ]

@app.get("/users")
def get_users_handler():
    return users[::-1]

@app.get("/users/{user_id}")
def get_user_by_id_handler(user_id:int):
    for user in users:
        if user["id"]==user_id:
            return user
    return {
        "message":"User"
    }
    
# @app.post("/users")
# def create_user_handler(payload:dict):
#     print(payload)
#     user_id=users[-1]["id"]+1
#     user=payload
#     user["id"]=user_id
#     users.append(user)
#     return {
#         "message":"User created successfully"
#     }
    
@app.post("/users")
def create_user_handler(payload:dict):
    print(payload)
    user_id=users[-1]["id"]+1
    user ={"id":user_id}
    user.update(payload)
    users.append(user)
    return {
        "message":"User created successfully",
        "data":user
    }
@app.put("/users/{user_id}")
def update_user_handler(user_id:int,payload:dict):
    for user in users:
        if user["id"]==user_id:
            user.update(payload)
            return {
                "message":"User updated successfully",
                "data":user
            }
    return {
        "message":"User not found"
    }
    
@app.delete("/users/{user_id}")
def delete_user_handler(user_id:int):
    for user in users:
        if user["id"]==user_id:
            users.remove(user)
            return {
                "message":"User deleted successfully"
            }
    return {
        "message":"User not found"
    }




# @app.get("/users")
# def get_users():
#     return ["user1","user2","user3"]


# @app.get("/users/{age}")
# def get_year_of_birth(age: int):
#     year_of_birth = datetime.now().year-age
#     print(datetime.now())
#     print(datetime.now().year)
#     print(datetime.now().month)
#     print(datetime.now().day)
#     print(datetime.now().date())
#     print(datetime.today())
#     print(datetime.now().minute)
    
#     return {
#         "age":age,
#         "year_of_birth":year_of_birth
#     }

