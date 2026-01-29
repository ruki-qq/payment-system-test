from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .payment import Payment
    from .user import User


class Account(Base):
    """
    Model for accounts
    """

    user_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("users.id"), nullable=False
    )
    balance: Mapped[int] = mapped_column(
        Integer, default=0, nullable=False
    )  # в копейках
    user: Mapped["User"] = relationship(back_populates="accounts", lazy="selectin")

    payments: Mapped["Payment"] = relationship(
        back_populates="account", lazy="selectin"
    )
