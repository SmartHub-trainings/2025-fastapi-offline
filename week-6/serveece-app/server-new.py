from fastapi import FastAPI
from pydantic import BaseModel,Field
from typing import Optional
import sqlite3

conn = sqlite3.connect("serveece_app.db")
cur = conn.cursor()
cur.execute("""create table if not exists services (id integer primary key autoincrement,
            title varchar(255),
            description text,
            low_price real,
            high_price real,
            is_published bool)""")
cur.execute("select * from services")
print(cur.fetchall())

class ServiceCreate(BaseModel):
    title:str
    description:Optional[str]=""
    low_price:float=Field(...,gt=300,lt=10000)
    high_price:float
    is_published:bool

app = FastAPI()


@app.get("/services")
def get_services_handler():
    conn = sqlite3.connect("serveece_app.db")
    cur = conn.cursor()
    cur.execute("select * from services")
    services = cur.fetchall()
    return services



@app.post("/services")
def create_service_handler(payload:ServiceCreate):
    conn = sqlite3.connect("serveece_app.db")
    cur = conn.cursor()
    cur.execute("insert into services (title,description,low_price,high_price,is_published) values (?,?,?,?,?)",(payload.title,payload.description,payload.low_price,payload.high_price,payload.is_published))
    conn.commit()
    return "Service created successfully"

