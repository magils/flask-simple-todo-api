import os
from enum import Enum, auto

class EnvironmentConfig(Enum):
    DEV = auto()
    PROD = auto()


class Config:
    API_TITLE = "flask-simple-todo-api"
    API_VERSION = "v1"
    OPENAPI_VERSION = '3.0.3'
    OPENAPI_URL_PREFIX = '/'
    OPENAPI_SWAGGER_UI_PATH = '/docs'
    OPENAPI_SWAGGER_UI_URL = 'https://cdn.jsdelivr.net/npm/swagger-ui-dist/'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'myV3rySeCR3tKEy'    
    DEFAULT_PAGE_SIZE = 20
    MAX_PAGE_SIZE = 100


class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///data.db"

class ProductionConfig(Config):
    SQLALCHEMY_DATABASE_URI = "sqlite:///data-prod.db"


configs = {
    EnvironmentConfig.DEV: DevelopmentConfig,
    EnvironmentConfig.PROD: ProductionConfig
}