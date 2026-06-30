from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

products = [
    {
        "id": 1,
        "code": "SP001",
        "name": "Laptop Dell",
        "price": 15000000,
        "stock": 10
    },
    {
        "id": 2,
        "code": "SP002",
        "name": "Mouse Logitech",
        "price": 350000,
        "stock": 50
    }
]

class ProductCreate(BaseModel):
    code: str
    name: str
    price: float
    stock: int

# Cập nhật status_code mặc định thành 201 Created khi thành công
@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    # Kiểm tra xem mã sản phẩm đã tồn tại trong danh sách chưa
    for p in products:
        if p["code"] == product.code:
            # Nếu tồn tại, trả về lỗi bằng HTTPException
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, 
                detail="Mã sản phẩm đã tồn tại"
            )

    # Nếu chưa tồn tại, tiến hành tạo sản phẩm mới
    new_product = {
        "id": len(products) + 1,
        "code": product.code,
        "name": product.name,
        "price": product.price,
        "stock": product.stock
    }
    products.append(new_product)
    
    return {
        "message": "Create product successfully",
        "data": new_product
    }
    
# Thêm HTTPException và status vào danh sách import của fastapi.

# Thêm status_code=status.HTTP_201_CREATED vào decorator @app.post("/products") để đáp ứng yêu cầu trả về mã HTTP 201 khi tạo thành công.

# Thêm vòng lặp for p in products để kiểm tra điều kiện trùng code. Nếu trùng sẽ lập tức raise HTTPException (trả về mã lỗi 400 Bad Request cùng thông báo).