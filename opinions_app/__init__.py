from . import cli_commands, error_handlers, views, api_views
from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from settings import Config
import os
app = Flask(__name__)
app.config.from_object(Config)
db = SQLAlchemy(app)
migrate = Migrate(app, db)
print('root_path:    ', app.root_path)
print('instance_path:', app.instance_path)
print('DB URI:       ', app.config['SQLALCHEMY_DATABASE_URI'])
print('CWD:          ', os.getcwd())
