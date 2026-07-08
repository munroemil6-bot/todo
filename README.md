# Todo App with Categories and SQLAlchemy

This folder contains a small Flask + SQLAlchemy example that shows how a Todo model can belong to a Category model using a one-to-many relationship.

## Project structure

- app.py - creates the Flask app and seeds sample data
- extensions.py - creates the SQLAlchemy database instance
- models.py - defines Category and Todo models

## Install dependencies

From this folder, run:

```bash
pip install -r requirements.txt
```

## Run the app

```bash
python app.py
```

The app will create a SQLite database file named todo.db in this folder.

## Explore in Flask shell

```bash
flask shell
```

Then import the models:

```python
from models import db, Category, Todo
```

## Create categories

```python
work = Category(name="Work")
db.session.add(work)
db.session.commit()
```

```python
personal = Category(name="Personal")
db.session.add(personal)
db.session.commit()
```

## Add todos using the relationship

```python
work = Category.query.filter_by(name="Work").first()

todo = Todo(title="Finish Flask project", completed=False, category=work)
db.session.add(todo)
db.session.commit()
```

## Add another todo

```python
todo = Todo(title="Study SQLAlchemy", completed=False, category=work)
db.session.add(todo)
db.session.commit()
```

## Add a todo to Personal

```python
personal = Category.query.filter_by(name="Personal").first()

todo = Todo(title="Buy groceries", completed=False, category=personal)
db.session.add(todo)
db.session.commit()
```

## Use back_populates

You can also add todos from the category side:

```python
work = Category.query.first()
work.todos.append(Todo(title="Prepare Presentation"))
db.session.commit()
```

Expanded usage (adding from the Category side with multiple columns)

```python
# You can create a Todo and append it to the category; SQLAlchemy will
# automatically set the `category_id` column for you when you commit.
work = Category.query.filter_by(name="Work").first()

# Create and append a todo (set any other columns your model has)
work.todos.append(Todo(title="Prepare Presentation"))

# You can also build a list and extend it in one call:
work.todos.extend([
    Todo(title="Meeting"),
    Todo(title="Send Emails"),
    Todo(title="Deploy Website"),
])

db.session.commit()
```

Notes:
- When you append to `category.todos`, SQLAlchemy populates `todo.category` and `todo.category_id` for you.
- Use `category.todos.append(...)` when you prefer to work from the parent side; use `todo.category = category` when working from the child side. Both produce the same DB result.

## View todos in a category

```python
work = Category.query.first()

for todo in work.todos:
    print(todo.title)
```

## Find a todo's category

```python
todo = Todo.query.first()
print(todo.category.name)
```

## View all categories and todos

```python
Category.query.all()
Todo.query.all()
```

## Filter todos by category

```python
work = Category.query.filter_by(name="Work").first()
work.todos
```

or

```python
Todo.query.filter_by(category_id=work.id).all()
```
