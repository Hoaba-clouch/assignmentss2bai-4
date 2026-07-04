from fastapi import FastAPI
from typing import List, Dict, Any

app = FastAPI()

# Dữ liệu sách có sẵn (giả lập từ database)
books: List[Dict[str, Any]] = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20},
    {"id": 6, "title": "Java Basic"},  # Sách thiếu trường quantity
    {"id": 7, "title": "Spring Boot", "quantity": -2}, # Sách có quantity âm
    {"id": 8, "title": "Go Lang", "quantity": 1}
]

@app.get("/books/low-stock", summary="Lấy danh sách sách sắp hết hàng")
async def get_low_stock_books():
    """
    Trả về danh sách các quyển sách có số lượng tồn kho nhỏ hơn hoặc bằng 5.
    Xử lý các trường hợp sách bị thiếu trường 'quantity' hoặc có 'quantity' âm.
    """
    low_stock_books = []
    for book in books:
        quantity = book.get("quantity")
        
        # Bẫy dữ liệu 1: Nếu sách thiếu trường 'quantity', bỏ qua
        if quantity is None:
            continue
        
        # Bẫy dữ liệu 2: Nếu sách có 'quantity' âm, bỏ qua
        if not isinstance(quantity, (int, float)) or quantity < 0:
            continue
        
        # Quy tắc nghiệp vụ: Sách được xem là sắp hết hàng nếu quantity <= 5
        if quantity <= 5:
            low_stock_books.append(book)
            
    if not low_stock_books:
        return {"message": "Không có sách nào sắp hết hàng", "data": []}
    else:
        return {"message": "Danh sách sách sắp hết hàng", "data": low_stock_books}

# Để chạy ứng dụng này, bạn có thể dùng lệnh:
# uvicorn main:app --reload
