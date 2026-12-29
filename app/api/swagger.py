from flasgger import Swagger
def init_swagger(app):
    Swagger(app, template={"swagger": "2.0", "info": {"title": "Academic RAG Q&A API", "version": "1.0"}})
