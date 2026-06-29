from flask import Blueprint, jsonify, request

from extensions import db
from models import Task

task_bp = Blueprint("task_bp", __name__)


@task_bp.route("/tasks", methods=["GET"])
def get_tasks():

    tasks = Task.query.all()

    return jsonify([task.to_dict() for task in tasks])


@task_bp.route("/tasks", methods=["POST"])
def add_task():

    data = request.json

    task = Task(
        title=data["title"],
        description=data.get("description"),
        deadline=data.get("deadline"),
        estimated_hours=data.get("estimated_hours"),
        priority=data.get("priority")
    )

    db.session.add(task)
    db.session.commit()

    return jsonify(task.to_dict()), 201