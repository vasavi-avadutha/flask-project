from flask import request
from ..models.product import product
from ..extensions import db

products=[
        {"id":1,"name":"Product A"},
        {"id":2,"name":"Product B"}
    ]

def fetch_products():
    print("*******Inside product services: fetch_products function")
    products_list = product.query.all()
    return [product.to_dict() for product in products_list]

def add_products(data):
    
    new_product = product(
        name = data.get('name'),
        price=data.get('price'),
        sku=data.get('sku'),
        category=data.get('category'),
        in_stock=data.get('in_stock',True)
    )
    db.session.add(new_product)
    db.session.commit()
    return new_product.to_dict()

def get_product_by_id(id):
    #data1 = [i for i in products if i["id"]==id]
    product1=product.query.get(id)
    if product1:
        return product1.to_dict()
    return None

def update(id,data):
    #new_update = {"id":data.get("id"),"name":data.get("name")}
    product2 = product.query.get(id)
    if not product2:
        return None
    product2.name= data.get('name',product2.name)
    product2.price= data.get('price',product2.price)
    product2.sku= data.get('sku',product2.sku)
    product2.category= data.get('category',product2.category)
    product2.in_stock= data.get('in_stock',product2.in_stock)

    db.session.commit()
    return product2.to_dict()

def delete_products_id(id):
    for e in products:
        if e["id"]==id:
            products.remove(e)
            return {"message":f"product with id {id} deleted successfully"}
        return None

