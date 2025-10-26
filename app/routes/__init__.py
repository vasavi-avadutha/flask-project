from .products import products_bp
from .employees import employee_bp
from .weather import weather_bp

def register_routes(app):
    print("222222222222222222222")
    app.register_blueprint(products_bp,url_prefix="/api/products")
    app.register_blueprint(employee_bp,url_prefix="/api/employee")
    app.register_blueprint(weather_bp,url_prefix="/api/weather")