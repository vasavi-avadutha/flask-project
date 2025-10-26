from flask import Flask,Blueprint,request,jsonify
from app.services.products_services import *

products_bp = Blueprint("products",__name__)

@products_bp.route('/',methods=["GET"])
def get_products():
    product_list =fetch_products()
    return jsonify(product_list),200

@products_bp.route('/',methods=["POST"])
def create_products():
    data =request.get_json() 
    data2 = add_products(data)
    return jsonify(data2),201

@products_bp.route('/<id>',methods=["GET"])
def get_product(id):
    data_id = get_product_by_id(id)
    return jsonify(data_id),200

@products_bp.route('/<int:id>',methods=["PUT"])
def update_product(id):
    data = request.get_json()
    new_product = update(id,data)
    return jsonify(new_product),200

@products_bp.route('/<int:id>', methods=['DELETE'])
def delete_products(id):
    message=delete_products_id(id)
    return jsonify({"Message":f"{message}"})
    




