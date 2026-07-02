from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
from database import engine, get_db

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Expense Tracker API Running"}


# ==========================================
# Create Initial Balance
# ==========================================

@app.post("/balance", response_model=schemas.InitialBalanceResponse)
def create_balance(balance: schemas.InitialBalanceCreate, db: Session = Depends(get_db)):
    new_balance = models.InitialBalance(
        total_amount=balance.total_amount
    )

    db.add(new_balance)
    db.commit()
    db.refresh(new_balance)

    return new_balance

# ==========================================
# Get Initial Balance
# ==========================================

@app.get("/balance", response_model=schemas.InitialBalanceResponse)
def get_balance(db: Session = Depends(get_db)):
    balance = db.query(models.InitialBalance).first()

    if not balance:
        raise HTTPException(status_code=404, detail="Initial Balance not found")

    return balance
# ==========================================
# Update Initial Balance
# ==========================================

@app.put("/balance/{id}", response_model=schemas.InitialBalanceResponse)
def update_balance(
    id: int,
    updated_balance: schemas.InitialBalanceCreate,
    db: Session = Depends(get_db)
):
    balance = db.query(models.InitialBalance).filter(models.InitialBalance.id == id).first()

    if not balance:
        raise HTTPException(status_code=404, detail="Initial Balance not found")

    balance.total_amount = updated_balance.total_amount

    db.commit()
    db.refresh(balance)

    return balance

# ==========================================
# Add Expense
# ==========================================

@app.post("/expenses", response_model=schemas.ExpenseResponse)
def add_expense(expense: schemas.ExpenseCreate, db: Session = Depends(get_db)):
    new_expense = models.Expense(
        expense_for=expense.expense_for,
        amount=expense.amount
    )

    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return new_expense

# ==========================================
# Get All Expenses
# ==========================================

@app.get("/expenses", response_model=list[schemas.ExpenseResponse])
def get_all_expenses(db: Session = Depends(get_db)):
    expenses = db.query(models.Expense).all()

    return expenses

# ==========================================
# Get Expense by ID
# ==========================================

@app.get("/expenses/{id}", response_model=schemas.ExpenseResponse)
def get_expense(id: int, db: Session = Depends(get_db)):
    expense = db.query(models.Expense).filter(models.Expense.id == id).first()

    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    return expense

# ==========================================
# Update Expense
# ==========================================

@app.put("/expenses/{id}", response_model=schemas.ExpenseResponse)
def update_expense(
    id: int,
    updated_expense: schemas.ExpenseCreate,
    db: Session = Depends(get_db)
):
    expense = db.query(models.Expense).filter(models.Expense.id == id).first()

    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    expense.expense_for = updated_expense.expense_for
    expense.amount = updated_expense.amount

    db.commit()
    db.refresh(expense)

    return expense

# ==========================================
# Delete Expense
# ==========================================

@app.delete("/expenses/{id}")
def delete_expense(id: int, db: Session = Depends(get_db)):
    expense = db.query(models.Expense).filter(models.Expense.id == id).first()

    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    db.delete(expense)
    db.commit()

    return {"message": "Expense deleted successfully"}

# ==========================================
# Create Saving Goals
# ==========================================

@app.post("/saving-goals", response_model=schemas.SavingGoalResponse)
def create_saving_goal(
    goal: schemas.SavingGoalCreate,
    db: Session = Depends(get_db)
):
    new_goal = models.SavingGoal(
        monthly_goal=goal.monthly_goal,
        weekly_goal=goal.weekly_goal,
        daily_goal=goal.daily_goal
    )

    db.add(new_goal)
    db.commit()
    db.refresh(new_goal)

    return new_goal

# ==========================================
# Get Saving Goals
# ==========================================

@app.get("/saving-goals", response_model=list[schemas.SavingGoalResponse])
def get_saving_goals(db: Session = Depends(get_db)):
    goals = db.query(models.SavingGoal).all()

    return goals

# ==========================================
# Update Saving Goals
# ==========================================

@app.put("/saving-goals/{id}", response_model=schemas.SavingGoalResponse)
def update_saving_goal(
    id: int,
    updated_goal: schemas.SavingGoalCreate,
    db: Session = Depends(get_db)
):
    goal = db.query(models.SavingGoal).filter(models.SavingGoal.id == id).first()

    if not goal:
        raise HTTPException(status_code=404, detail="Saving Goal not found")

    goal.monthly_goal = updated_goal.monthly_goal
    goal.weekly_goal = updated_goal.weekly_goal
    goal.daily_goal = updated_goal.daily_goal

    db.commit()
    db.refresh(goal)

    return goal