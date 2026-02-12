
# order history
# track order
# payment modes
# return
# cancel order
# support
# recommendations
# update profile
# update password
# filter
# share product link
# upload image and find similar products
# voice search
from sqlalchemy import create_engine
Base=declarative_base()

class Cart(Base):
    __tablename__="cart"
    id=Column(Integer,primary_key=True)
    user_id=Column(Integer)
    product_id=Column(Integer)
    quantity=Column(Integer)
    total_price=Column(Integer)

class wishlist(Base):
    __tablename__="wishlist"
    id=Column(Integer,primary_key=True)
    user_id=Column(Integer)
    product_id=Column(Integer)
    price=Column(Integer)
    quantity=Column(Integer)
    total_price=Column(Integer)

class product_review(Base):
    __tablename__="product_review"
    id=Column(Integer,primary_key=True)
    user_id=Column(Integer)
    product_id=Column(Integer)
    review=Column(String)
    rating=Column(Integer)
    

class Product(Base):
    __tablename__="products"
    id=Column(Integer,primary_key=True)
    name=Column(String)
    price=Column(Integer)
    description=Column(String)
    image=Column(String)
    size=Column(String)# 7 size
    color=Column(String)#20 color
    category=Column(String)# 100 category
    brand=Column(String)# 100 brand
    is_prime=Column(Boolean)
    tax_percent=Column(Integer)

class User(Base):
    __tablename__="users"
    id=Column(Integer,primary_key=True)
    name=Column(String)
    email=Column(String)
    password=Column(String)
    address=Column(String)
    phone=Column(Integer)
    is_prime=Column(Boolean)

class Order(Base):
    __tablename__="orders"
    id=Column(Integer,primary_key=True)
    user_id=Column(Integer)
    order_id=Column(Integer)
    payment_mode=Column(String)
    payment_status=Column(String)
    order_date=Column(String)
    delivery_date=Column(String)
    delivery_status=Column(String)

class order_details(Base):
    __tablename__="order_details"
    id=Column(Integer,primary_key=True)
    order_id=Column(Integer)
    product_id=Column(Integer)
    quantity=Column(Integer)
    total_price=Column(Integer)
    

    
