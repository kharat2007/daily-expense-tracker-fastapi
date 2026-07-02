from pydantic import BaseModel
from decimal import Decimal
from datetime import datetime

# ==========================
# Initial Balance Schemas
# ==========================

class InitialBalanceCreate(BaseModel):
    total_amount: Decimal


class InitialBalanceResponse(BaseModel):
    id: int
    total_amount: Decimal
    created_at: datetime

    class Config:
        from_attributes = True


# ==========================
# Expense Schemas
# ==========================

class ExpenseCreate(BaseModel):
    expense_for: str
    amount: Decimal


class ExpenseResponse(BaseModel):
    id: int
    expense_for: str
    amount: Decimal
    created_at: datetime

    class Config:
        from_attributes = True


# ==========================
# Saving Goal Schemas
# ==========================

class SavingGoalCreate(BaseModel):
    monthly_goal: Decimal
    weekly_goal: Decimal
    daily_goal: Decimal


class SavingGoalResponse(BaseModel):
    id: int
    monthly_goal: Decimal
    weekly_goal: Decimal
    daily_goal: Decimal

    class Config:
        from_attributes = True