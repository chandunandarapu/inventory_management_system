from fastapi import FastAPI

from app.database import Base, engine

from app.models.product import Product
from app.models.customer import Customer
from app.models.order import Order
from app.models.order_item import OrderItem

from app.routers import products
from app.routers import customers
from app.routers import orders
from app.routers import dashboard

app = FastAPI(
    title="Inventory Management API"
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Register routers
app.include_router(products.router)
app.include_router(customers.router)
app.include_router(orders.router)
app.include_router(dashboard.router)


@app.get("/")
def home():
    return {
        "message": "Inventory API Running"
    }