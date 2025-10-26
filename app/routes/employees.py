from flask import Flask,Blueprint,request,jsonify
from app.services.employee_services import *

#app = Flask(__name__)

employee_bp = Blueprint("employees",__name__)

@employee_bp.route('/',methods=["GET"])
def get_employees():
    employee_list =fetch_employees()
    return jsonify(employee_list),200

@employee_bp.route('/',methods=["POST"])
def add_employee():
    data = request.get_json()
    data1 = create_employee(data)
    return jsonify(data1)

#<id> is the url parameter
@employee_bp.route('/<int:id>',methods=["GET"])
def get_employee(id):
    data = get_employee_by_id(id)
    return jsonify(data),200

@employee_bp.route('/<int:id>',methods=["PUT"])
def update_employee(id):
    data = request.get_json()
    new_product = update(id,data)
    return jsonify(new_product),200

@employee_bp.route('/<int:id>', methods=['DELETE'])
def delete_employee(id):
    message=delete_employee_id(id)
    return jsonify({"Message":f"{message}"})
   






