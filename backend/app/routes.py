from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models import Todo

todo_bp = Blueprint('todos', __name__)


@todo_bp.route('/todos', methods=['GET'])
def get_todos():
    todos = Todo.query.order_by(Todo.created_at.desc()).all()
    return jsonify([todo.to_dict() for todo in todos]), 200


@todo_bp.route('/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    todo = Todo.query.get_or_404(todo_id)
    return jsonify(todo.to_dict()), 200

@todo_bp.route('/todos', methods=['POST'])
def create_todo():
    data = request.get_json()

    if not data or not data.get('title', '').strip():
        return jsonify({'error': 'Title is required'}), 400

    new_todo = Todo(
        title=data.get('title').strip(),
        description=data.get('description', '').strip() if data.get('description') else None
    )

    db.session.add(new_todo)
    db.session.commit()

    return jsonify(new_todo.to_dict()), 201


@todo_bp.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    todo = Todo.query.get_or_404(todo_id)
    data = request.get_json()

    if not data:
        return jsonify({'error': 'No data provided'}), 400

    if 'title' in data:
        if not data['title'].strip():
            return jsonify({'error': 'Title cannot be empty'}), 400
        todo.title = data['title'].strip()

    if 'description' in data:
        todo.description = data['description'].strip() if data['description'] else None

    if 'completed' in data:
        todo.completed = bool(data['completed'])

    db.session.commit()

    return jsonify(todo.to_dict()), 200


@todo_bp.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    todo = Todo.query.get_or_404(todo_id)

    db.session.delete(todo)
    db.session.commit()

    return '', 204