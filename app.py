from flask import Flask

from extensions import db
from models import Category, Todo


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///todo.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    with app.app_context():
        db.create_all()
        seed_sample_data()

    return app


def seed_sample_data() -> None:
    if Category.query.first() is not None:
        return

    work = Category(name="Work")
    personal = Category(name="Personal")
    db.session.add_all([work, personal])
    db.session.commit()

    db.session.add_all(
        [
            Todo(title="Finish Flask project", category=work),
            Todo(title="Study SQLAlchemy", category=work),
            Todo(title="Buy groceries", category=personal),
        ]
    )
    db.session.commit()


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
