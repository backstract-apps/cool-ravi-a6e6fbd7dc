from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Asasa(Base):
    __tablename__ = "asasa"

    id = Column(Integer, primary_key=True, autoincrement=True)


class MaysonRequestLogger(Base):
    __tablename__ = "mayson_request_logger"

    id = Column(Integer, primary_key=True, autoincrement=True)
    ts_utc = Column(DateTime, autoincrement=True, server_default=text("now()"))
    method = Column(Text, nullable=True, autoincrement=True)
    path = Column(Text, nullable=True, autoincrement=True)
    status_code = Column(Integer, nullable=True)
    duration_ms = Column(Float, nullable=True, autoincrement=True)
    client_ip = Column(Text, nullable=True, autoincrement=True)
    user_agent = Column(Text, nullable=True, autoincrement=True)
    content_length = Column(Integer, nullable=True)
    style = Column(Text, nullable=True, autoincrement=True)
    message = Column(Text, nullable=True, autoincrement=True)


class TableOne(Base):
    __tablename__ = "table_one"

    id = Column(Integer, primary_key=True, autoincrement=True)
    col3 = Column(String, nullable=True, autoincrement=True)
    ZXzXZX = Column(String, nullable=True, autoincrement=True)
    ZXZXZ = Column(DateTime, nullable=True, autoincrement=True, server_default=text("now()"))


class TableThree(Base):
    __tablename__ = "table_three"

    id = Column(Integer, primary_key=True, autoincrement=True)
    col1 = Column(String, nullable=True, autoincrement=True)
    col2 = Column(String, nullable=True, autoincrement=True)
    col3 = Column(String, nullable=True, autoincrement=True)


class TableTwo(Base):
    __tablename__ = "table_two"

    id = Column(Integer, primary_key=True, autoincrement=True)
    col1 = Column(String, nullable=True, autoincrement=True)
    col2 = Column(String, nullable=True, autoincrement=True)
    col3 = Column(String, nullable=True, autoincrement=True)


