from fastapi import FastAPI , Path , HTTPException
from pydantic import Field,BaseModel
import json , os

file = "books.json"
app = FastAPI()

def load_data():
    
    if not os.path.exists(file):
        return []
        
    with open(file , "r")as f:
        return json.load(f)

def save_data(data):
    with open(file , "w")as f:
        json.dump(data , f , indent=4)
    
class Book(BaseModel):
    title:str=Field(...)
    author:str=Field(...)
    price:float=Field(...)
    available:bool=Field(...)
    
@app.get("/book")
def get_book():
    return load_data()

@app.get("/book/sorted")
def sorted_book():
    books = load_data()
    
    for book in books:
        book["discount"] = round(book["price"]*2,10)
        
    books.sort(key=lambda x:x["discount"] , reverse=True)
    return books

@app.delete("/book/{book_id}")
def delete_book(book_id:int=Path(...)):
    
    books = load_data()
    
    for book in books:
        if book["id"] ==book_id:
            books.remove(book)
            save_data(books)
            return {"message" : {f"book with id {book_id} not exist"}}
    raise HTTPException(status_code=400)

@app.post("/books")
def add_book(book:Book):
    books = load_data()
    
    new_id = max([b["id"] for b in books] , default=0)+1
    new_book = book.model_dump()
    new_book["id"] = new_id
    books.append(new_book)
    save_data(books)
    print("book added successfully!!")
    
    return {"message":"book added successfully"}

class BookUpdate(BaseModel):
    title:str | None = None
    author:str | None = None
    price:float | None = None
    available:bool | None = None
    
@app.put("/books/{book_id}")
def update_book(book_id:int=Path(...) , book:BookUpdate=...):
    books = load_data()
    
    for ex_book in books:
        if ex_book["id"] == book_id:
            update= book.model_dump()
            ex_book.update(update)
            save_data(books)
        
            return {"message" : "book updated successfully"}
    
    raise HTTPException(status_code=404)

@app.patch("/books/{book_id}")
def update_book(book_id:int=Path(...) , book:BookUpdate=...):
    books = load_data()
    
    for ex_book in books:
        if ex_book["id"] == book_id:
            update= book.model_dump(exclude_unset=True)
            ex_book.update(update)
            save_data(books)
        
            return {"message" : "book updated successfully"}
    
    raise HTTPException(status_code=404)


        