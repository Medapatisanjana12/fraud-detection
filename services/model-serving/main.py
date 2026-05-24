from fastapi import FastAPI
from pydantic import BaseModel
import random

app = FastAPI()

class Transaction(BaseModel):
    transaction_id: int
    amount: float
    user_id: int
    merchant_id: int

@app.post("/predict")
def predict(transaction: Transaction):

    fraud_score = random.uniform(0, 1)

    return {
        "transaction_id": transaction.transaction_id,
        "fraud_score": fraud_score,
        "is_fraud": fraud_score > 0.7
    }
