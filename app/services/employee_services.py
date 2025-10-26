from flask import request
from ..models.employee import Employee
from ..extensions import db

employees=[
        {"id":1,"name":"A"},
        {"id":2,"name":"B"}
    ]

def fetch_employees():
    print("*******Inside product services: fetch_products function")
    employees_list = Employee.query.all()
    return [employees_list.to_dict() for product in employees_list]

def create_employee(data):
    
    new_product = Employee(
        name =data.get('name'),
        salary=data.get('salary'),
        department=data.get('department'),
        location=data.get('location')
    )
    db.session.add(new_product)
    db.session.commit()
    return new_product.to_dict()

def get_employee_by_id(id):
    #data1 = [i for i in products if i["id"]==id]
    product1=Employee.query.get(id)
    if product1:
        return product1.to_dict()
    return None

def update(id,data):
    #new_update = {"id":data.get("id"),"name":data.get("name")}
    product2 = Employee.query.get(id)
    if not product2:
        return None
    product2.name= data.get('name',product2.name)
    product2.salary= data.get('salary',product2.salary)
    #product2.sku= data.get('sku',product2.sku)
    product2.depatment= data.get('department',product2.department)
    product2.location= data.get('location',product2.location)

    db.session.commit()
    return product2.to_dict()

def delete_employee_id(id):
    employee = Employee.query.get(id)
    if not employee: return None
    db.session.delete(employee)
    db.session.commit()
    return {"message":f"employee with id {id} deleted successfully"}
    

