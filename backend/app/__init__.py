import os
from flask import Flask, jsonify
from config import config_by_name
from app.extensions import db, migrate, cors


def create_app(config_name=None):
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'development')

    app = Flask(__name__)
    app.config.from_object(config_by_name[config_name])

    db.init_app(app)
    migrate.init_app(app, db)

    allowed_origins = os.environ.get(
        'FRONTEND_ORIGIN',
        'http://localhost:5173'
    ).split(',')
    cors.init_app(app, resources={r"/api/*": {"origins": allowed_origins}})

    from app.routes import todo_bp
    app.register_blueprint(todo_bp, url_prefix='/api')

    @app.errorhandler(404)
    def not_found(e):
        return jsonify({'error': 'Resource not found'}), 404

    @app.errorhandler(400)
    def bad_request(e):
        return jsonify({'error': 'Bad request'}), 400

    @app.errorhandler(500)
    def server_error(e):
        db.session.rollback()
        return jsonify({'error': 'Internal server error'}), 500

    with app.app_context():
        db.create_all()

    return app