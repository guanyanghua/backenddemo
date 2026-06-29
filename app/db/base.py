from sqlalchemy.orm import declarative_base

Base = declarative_base()

# Import all models here so SQLAlchemy can register tables before create_all.
from app.models import user  # noqa: E402,F401
