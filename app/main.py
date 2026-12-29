from flask import Flask
from app.api.endpoints import bp
from app.api.swagger import init_swagger

def create_app():
    app = Flask(__name__)
    app.register_blueprint(bp)
    init_swagger(app)  # interactive docs at /apidocs
    return app

app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
