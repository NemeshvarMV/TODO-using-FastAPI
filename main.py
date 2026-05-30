from fastapi import FastAPI, Depends, HTTPException
from schemas import Todo as TodoSchema, TodoCreate
from sqlalchemy.orm import Session
from database import SessionLocal, Base, engine
from models import Todo
app = FastAPI()

Base.metadata.create_all(bind = engine) # This line creates the tables in the database based on the SQLAlchemy models defined in your application. It uses the metadata from the Base class to generate the necessary SQL commands to create the tables if they do not already exist.

# Dependency for db session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#POST - create todo
@app.post('/todos', response_model= TodoSchema)
def create(todo: TodoCreate, db : Session = Depends(get_db)):
    db_todo = Todo(**todo.dict()) # **todo.dict() unpacks the fields of the Pydantic model into keyword arguments that match the fields of the SQLAlchemy model.
    db.add(db_todo) 
    db.commit()
    db.refresh(db_todo)
    return db_todo

#GET - all todos
@app.get('/todos', response_model=list[TodoSchema])
def read_todos(db:Session = Depends(get_db)):
    return db.query(Todo).all()

#GET - get single todo
@app.get('/todos/{todo_id}', response_model=TodoSchema)
def read_todo(todo_id:int,db:Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="No todo found !")
    return todo

#PUT - update todo
@app.put('/todos/{todo_id}', response_model=TodoSchema)
def update_todo(todo_id:int, updated: TodoCreate, db:Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="No todo found !")
    for key, value in updated.dict().items():
        setattr(todo, key, value)
    db.commit()
    db.refresh(todo)
    return todo

#DELETE - delete todo
@app.delete('/todos/{todo_id}')
def delete_todo(todo_id, db:Session=Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code = 404, detail = "No Todo found !")
    db.delete(todo)
    db.commit()
    return {"message":"Todo deleted succesfully"}

