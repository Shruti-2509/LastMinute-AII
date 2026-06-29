from extensions import db

class Task(db.Model):
    __tablename__ = "tasks"

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False)

    description = db.Column(db.Text)

    deadline = db.Column(db.String(100))

    estimated_hours = db.Column(db.Float)

    priority = db.Column(db.String(50))

    status = db.Column(db.String(50), default="Pending")

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "deadline": self.deadline,
            "estimated_hours": self.estimated_hours,
            "priority": self.priority,
            "status": self.status
        }