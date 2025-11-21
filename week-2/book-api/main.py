from fastapi import FastAPI

app = FastAPI()

users =[{
    "fist_name":"Esther",
    "last_name":"Charles",
    "age":16,
    "is_married":True
}]

@app.get("/users")
def get_users_handler():
    return users

# @app.get("/users")
# def get_users():
#     return "Hey, How are you?"

# @app.get("/profile")
# def get_profile():
#     print("This is me")
#     return {
#         "name": "Esther",
#         "age": 25,
#         "city": "London"
#     }
    
    