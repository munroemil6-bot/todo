from extensions import db


class Category(db.Model):
    __tablename__ = "category"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)

    todos = db.relationship("Todo", back_populates="category", cascade="all, delete-orphan",)

    def __repr__(self) -> str:
        return f"Category(id={self.id!r}, name={self.name!r})"


class Todo(db.Model):
    __tablename__ = "todo"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)

    category_id = db.Column(db.Integer,db.ForeignKey("category.id"), nullable=False,)

    category = db.relationship("Category", back_populates="todos",)

    def __repr__(self) -> str:
        return f"Todo(id={self.id!r}, title={self.title!r})"



