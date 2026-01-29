from enum import Enum
from typing import TYPE_CHECKING

from sqlalchemy import (
    String,
    Enum as SQLEnum,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .account import Account


class Role(str, Enum):
    """
    Roles for users
    """

    USER = "user"
    ADMIN = "admin"


class User(Base):
    """
    Model for users
    """

    email: Mapped[str] = mapped_column(String, unique=True, index=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String, nullable=False)
    full_name: Mapped[str] = mapped_column(String, nullable=False)
    role: Mapped[Enum] = mapped_column(SQLEnum(Role), default=Role.USER, nullable=False)

    accounts: Mapped["Account"] = relationship(back_populates="user")
