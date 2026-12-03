# Alembic Database Migrations

## 1. Install Alembic

Inside your activated virtual environment, run:

``` bash
pip install alembic
```

## 2. Initialize Alembic

Run this once from your project root:

``` bash
alembic init alembic
```

This generates a folder structure similar to:

``` text
project-manager-api/
│
├── alembic/
│   ├── versions/
│   ├── env.py
│   └── script.py.mako
│
├── app/
│   ├── models.py
│   ├── database.py
│   └── main.py
│
├── alembic.ini
└── requirements.txt
```

## 3. Configure Alembic

Open `alembic/env.py`.

Find:

``` python
target_metadata = None
```

Import your SQLAlchemy `Base` and models:

``` python
from app.config import setting
from app.database import Base
from app import models

config.set_main_option("sqlalchemy.url", setting.database_url)
```

Importing `models` ensures SQLAlchemy knows about your models when
Alembic checks for changes.

Also, configure your database URL in `alembic.ini`:

``` ini
sqlalchemy.url = your_database_url
```

Alternatively, you can configure it directly through your existing
database settings in `env.py`.

## 4. Generate a migration

For example, suppose you want to add a `description` column to your
`Project` model:

``` python
class Project(Base):
    __tablename__ = "projects"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    description: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )
```

Run:

``` bash
alembic revision --autogenerate -m "add description to projects"
```

Alembic compares your SQLAlchemy models against your existing database
and generates a migration file.

## 5. Apply the migration

Run:

``` bash
alembic upgrade head
```

This applies the generated changes to your database.
