from fastapi import FastAPI
from pydantic import BaseModel,Field
from typing import Optional

class ServiceCreate(BaseModel):
    title:str
    description:Optional[str]=""
    low_price:float=Field(...,gt=300,lt=10000)
    high_price:float
    is_published:bool

app = FastAPI()
services =[
    {
        "title":"Laundry",
        "description":"Easily do your laundry services from the confort of your home.",
        "low_price":200,
        "high_price":800,
        "is_published":True
    }
]

@app.get("/services")
def get_services_handler():
    return services

# @app.post("/services")
# def create_service_handler(payload:dict):
#     service=payload
#     if not service.get("title"):
#         return "Title is required"
#     if not service.get("description"):
#         return "Description is required"
#     if not service.get("low_price"):
#         return "Low price is required"
#     if not service.get("high_price"):
#         return "High price is required"

    
#     services.append(payload)
#     return "Service created successfully"

# @app.post("/services")
# def create_service_handler(payload:dict):
#     errors=[]
#     service=payload
#     if not service.get("title"):
#         errors.append("Title is required")
#     if not service.get("description"):
#         errors.append("Description is required")
#     if not service.get("low_price"):
#         errors.append("Low price is required")
#     if not service.get("high_price"):
#         errors.append("High price is required")
#     if errors:
#         return errors

    
#     services.append(payload)
#     return "Service created successfully"

# @app.post("/services")
# def create_service_handler(payload:dict):
#     filds =['title','description','low_price','high_price']
#     errors=[]
#     service=payload
    
#     for field in filds:
#         if not service.get(field):
#             errors.append(f"{field} is required")
#     if errors:
#         return errors
    
#     services.append(payload)
#     return "Service created successfully"


@app.post("/services")
def create_service_handler(payload:ServiceCreate):

    services.append(payload)
    return "Service created successfully"

