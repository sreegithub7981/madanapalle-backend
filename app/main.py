from fastapi import FastAPI
from sqlalchemy.orm import Session
from database import SessionLocal
from models import User, Product, Shop, Order
from database import engine
from app.database import SessionLocal, engine
from app.models import User, Product, Shop, Order, Base
from models import Base


from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)


app = FastAPI()

app.add_middleware(
    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)


@app.post("/register")
def register(user: dict):

    db: Session = SessionLocal()

    existing_user = db.query(User).filter(
        User.name == user["name"]
    ).first()

    if existing_user:

        return {
            "message": "User Already Exists"
        }

    new_user = User(
        name=user["name"],
        password=user["password"]
    )

    db.add(new_user)

    db.commit()

    db.close()

    return {
        "message": "User Registered Successfully"
    }
@app.post("/login")
def login(user: dict):

    db: Session = SessionLocal()

    existing_user = db.query(User).filter(
        User.name == user["name"]
    ).first()

    if not existing_user:

        return {
            "message": "User Not Found"
        }

    if existing_user.password != user["password"]:

        return {
            "message": "Wrong Password"
        }

    return {
        "message": "Login Successful"
    }

@app.post("/orders")
def place_order(order: dict):

    print(order)

    db: Session = SessionLocal()

    try:

        shop = db.query(Shop).filter(
            Shop.shop_name == order["shop_name"]
        ).first()

        owner_name = ""

        if shop:
            owner_name = shop.owner_name

        new_order = Order(

            customer_name=order["customer_name"],

            customer_phone=order["customer_phone"],

            product_name=order["product_name"],

            shop_name=order["shop_name"],

            owner_name=owner_name,

            quantity=order["quantity"],
             status="Pending"
        )

        db.add(new_order)

        db.commit()

        db.refresh(new_order)

        return {
            "message": "Order Placed Successfully"
        }

    finally:

        db.close()

@app.get("/orders/{owner_name}")
def get_orders(owner_name: str):

    db: Session = SessionLocal()

    try:

        orders = db.query(Order).filter(
            Order.owner_name == owner_name
        ).all()

        result = []

        for order in orders:

            result.append({

                "id": order.id,

                "customer_name": order.customer_name,

                "customer_phone": order.customer_phone,

                "product_name": order.product_name,

                "shop_name": order.shop_name,

                "owner_name": order.owner_name,

                "quantity": order.quantity,
                "status": order.status
            })

        return result

    finally:

        db.close()
        
@app.put("/orders/{order_id}")
def update_order_status(order_id: int):

    db: Session = SessionLocal()

    try:

        order = db.query(Order).filter(
            Order.id == order_id
        ).first()

        if not order:

            return {
                "message": "Order not found"
            }

        order.status = "Ready for Pickup"

        db.commit()

        return {
            "message": "Order updated"
        }

    finally:

        db.close()        
        
        

@app.post("/shops")
def create_shop(shop: dict):

    db: Session = SessionLocal()

    new_shop = Shop(
        shop_name=shop["shop_name"],
        owner_name=shop["owner_name"]
    )

    db.add(new_shop)

    db.commit()

    db.close()

    return {
        "message": "Shop Created Successfully"
    }

@app.get("/shops/{owner_name}")
def get_shop(owner_name: str):

    db: Session = SessionLocal()

    shop = db.query(Shop).filter(
        Shop.owner_name == owner_name
    ).first()

    if not shop:

        return {
            "message": "No Shop Found"
        }

    return shop

@app.get("/products")
def get_products():

    db: Session = SessionLocal()

    products = db.query(Product).all()

    return products


@app.post("/products")
def add_product(product: dict):

    db: Session = SessionLocal()

    new_product = Product(
    name=product["name"],
    price=product["price"],
    shop_name=product["shop_name"],
    image_url=product["image_url"])

    db.add(new_product)

    db.commit()

    db.close()

    return {
        "message": "Product Added Successfully"
    }
@app.get("/customer-orders/{customer_name}")
def get_customer_orders(customer_name: str):

    db: Session = SessionLocal()

    try:

        orders = db.query(Order).filter(
            Order.customer_name == customer_name
        ).all()

        result = []

        for order in orders:

            result.append({
                "id": order.id,
                "product_name": order.product_name,
                "shop_name": order.shop_name,
                "quantity": order.quantity,
                "status": order.status
            })

        return result

    finally:

        db.close()
