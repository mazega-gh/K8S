from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
import models, schemas, auth
from database import engine, get_db

# models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Car API - Salova A.S.")

#АВТОРИЗАЦИЯ

@app.post("/auth/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(models.User).filter(models.User.username == user.username).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    
    hashed_pwd = auth.get_password_hash(user.password)
    db_user = models.User(username=user.username, hashed_password=hashed_pwd)
    db.add(db_user)
    db.commit()
    return {"message": "User created"}

@app.post("/auth/login") 
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == form_data.username).first()
    if not user or not auth.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Incorrect username or password") 
    
    access_token = auth.create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

#СУЩНОСТЬ CAR

@app.get("/entities", response_model=list[schemas.CarResponse])
def get_cars(db: Session = Depends(get_db), current_user: str = Depends(auth.get_current_user)):
    return db.query(models.Car).all()

@app.get("/entities/{item_id}", response_model=schemas.CarResponse)
def get_car(item_id: int, db: Session = Depends(get_db), current_user: str = Depends(auth.get_current_user)):
    car = db.query(models.Car).filter(models.Car.id == item_id).first()
    if not car:
        raise HTTPException(status_code=404, detail="Car not found")
    return car

@app.post("/entities", response_model=schemas.CarResponse, status_code=201) 
def create_car(car: schemas.CarCreate, db: Session = Depends(get_db), current_user: str = Depends(auth.get_current_user)):
    new_car = models.Car(**car.dict())
    db.add(new_car)
    db.commit()
    db.refresh(new_car)
    return new_car 

@app.put("/entities/{item_id}", response_model=schemas.CarResponse)
def update_car(item_id: int, car_update: schemas.CarCreate, db: Session = Depends(get_db), current_user: str = Depends(auth.get_current_user)):
    db_car = db.query(models.Car).filter(models.Car.id == item_id).first()
    if not db_car:
        raise HTTPException(status_code=404, detail="Car not found")
    
    for key, value in car_update.dict().items():
        setattr(db_car, key, value)
    
    db.commit()
    db.refresh(db_car)
    return db_car

@app.patch("/entities/{item_id}", response_model=schemas.CarResponse)
def patch_car(item_id: int, car_update: dict, db: Session = Depends(get_db), current_user: str = Depends(auth.get_current_user)):
    db_car = db.query(models.Car).filter(models.Car.id == item_id).first()
    if not db_car:
        raise HTTPException(status_code=404, detail="Car not found")
    
    for key, value in car_update.items():
        if hasattr(db_car, key):
            setattr(db_car, key, value)
    
    db.commit()
    db.refresh(db_car)
    return db_car

@app.delete("/entities/{item_id}")
def delete_car(item_id: int, db: Session = Depends(get_db), current_user: str = Depends(auth.get_current_user)):
    db_car = db.query(models.Car).filter(models.Car.id == item_id).first()
    if not db_car:
        raise HTTPException(status_code=404, detail="Car not found")
    
    db.delete(db_car)
    db.commit()
    return {"message": f"Car {item_id} deleted successfully"}