from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Create the FastAPI app
app = FastAPI(
    title="FastAPI Docker Demo App",
    description="A sample FastAPI application with CRUD operations, running in Docker.",
    version="2.0.0"
)

# ✅ In-memory database (simple Python list)
products = [
    {"id": 1, "name": "Laptop", "price": 75000},
    {"id": 2, "name": "Mouse", "price": 800},
    {"id": 3, "name": "Keyboard", "price": 1200},
]

# ✅ Pydantic model for validation
class Product(BaseModel):
    name: str
    price: float


# 🏠 Root route
@app.get("/")
def home():
    return {"message": "Welcome to the FastAPI Docker Demo App!"}


# 📦 Get all products
@app.get("/products")
def get_products():
    return {"total": len(products), "products": products}


# 🔍 Get a single product by ID
@app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")


# ➕ Add a new product
@app.post("/products")
def add_product(item: Product):
    new_id = max(p["id"] for p in products) + 1 if products else 1
    new_product = {"id": new_id, "name": item.name, "price": item.price}
    products.append(new_product)
    return {"message": "Product added successfully!", "product": new_product}


# 🔁 Update an existing product
@app.put("/products/{product_id}")
def update_product(product_id: int, item: Product):
    for product in products:
        if product["id"] == product_id:
            product["name"] = item.name
            product["price"] = item.price
            return {"message": "Product updated successfully!", "product": product}
    raise HTTPException(status_code=404, detail="Product not found")


# ❌ Delete a product
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return {"message": f"Product with ID {product_id} deleted successfully!"}
    raise HTTPException(status_code=404, detail="Product not found")
