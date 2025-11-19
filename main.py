from fastapi import FastAPI

app = FastAPI()

# Fake database of users
users = {
    "ali": {"pin": 1111, "balance": 10000},
    "faiza": {"pin": 2222, "balance": 5000},
    "ahmed": {"pin": 3333, "balance": 8000}
}


# --------------------------
# 1️⃣ AUTHENTICATE USER
# --------------------------
@app.get("/authenticate")
async def authenticate(name: str, pin_number: int):
    name = name.lower()

    if name not in users:
        return {"message": "User not found"}

    if users[name]["pin"] != pin_number:
        return {"message": "Invalid PIN"}

    return {
        "message": f"Welcome {name}",
        "bank_balance": users[name]["balance"]
    }


# --------------------------
# 2️⃣ BANK TRANSFER
# --------------------------
@app.post("/bank-transfer")
async def bank_transfer(sender: str, pin_number: int, recipients_name: str, amount: int):

    sender = sender.lower()
    recipients_name = recipients_name.lower()

    # Check users exist
    if sender not in users:
        return {"message": "Sender does not exist"}

    if recipients_name not in users:
        return {"message": "Recipient does not exist"}

    # Check PIN match
    if users[sender]["pin"] != pin_number:
        return {"message": "Invalid PIN"}

    # Check sufficient balance
    if users[sender]["balance"] < amount:
        return {"message": "Insufficient balance"}

    # Process transfer
    users[sender]["balance"] -= amount
    users[recipients_name]["balance"] += amount

    return {
        "message": "Transfer Successful",
        "sender_new_balance": users[sender]["balance"],
        "receiver_new_balance": users[recipients_name]["balance"]
    }
