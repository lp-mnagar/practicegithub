import random
from collections import defaultdict

def generate_transactions(num_records):
    customers = ["C1", "C2", "C3", "C4", "C5"]
    statuses = ["SUCCESS", "FAILED"]

    transactions = []

    for txn_id in range(1001, 1001 + num_records):
        transaction = {
            "txn_id": txn_id,
            "customer": random.choice(customers),
            "amount": random.randint(100, 5000),
            "status": random.choice(statuses)
        }
        transactions.append(transaction)

    return transactions

data = generate_transactions(20)

customer_total = defaultdict(int)
success_count = 0
failed_count = 0

for txn in data:
    customer_total[txn["customer"]] += txn["amount"]

    if txn["status"] == "SUCCESS":
        success_count += 1
    else:
        failed_count += 1

highest_customer = max(customer_total, key=customer_total.get)

print("Customer Totals:")
for customer, total in customer_total.items():
    print(customer, "->", total)

print("\nSummary")
print("Success Transactions:", success_count)
print("Failed Transactions:", failed_count)

print(
    "\nTop Customer:",
    highest_customer,
    "with amount",
    customer_total[highest_customer]
)

print("\nSample Transactions:")
for txn in data[:5]:
    print(txn)