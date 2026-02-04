from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

import models
from database import engine, SessionLocal

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# create tables
models.Base.metadata.create_all(bind=engine)

# database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# POST: save message in database
@app.post("/contact")
def create_message(
    name: str,
    email: str,
    message: str,
    db: Session = Depends(get_db)
):
    msg = models.Message(
        name=name,
        email=email,
        message=message
    )
    db.add(msg)
    db.commit()
    db.refresh(msg)

    return {
        "status": "success",
        "message": "Message saved in database"
    }

# GET: admin read messages
@app.get("/messages")
def read_messages(db: Session = Depends(get_db)):
    return db.query(models.Message).all()









