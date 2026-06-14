from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base


class Activity(Base):
    __tablename__ = "activities"

    id = Column(Integer, primary_key=True, index=True)
    group_id = Column(Integer, ForeignKey("groups.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    expense_id = Column(Integer, ForeignKey("expenses.id"), nullable=True)
    settlement_id = Column(Integer, ForeignKey("settlements.id"), nullable=True)
    action = Column(String, nullable=False)  # e.g. "added expense", "settled debt"
    description = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    group = relationship("Group", back_populates="activities")
    user = relationship("User", back_populates="activities")
    expense = relationship("Expense", back_populates="activities")
    settlement = relationship("Settlement", back_populates="activities")