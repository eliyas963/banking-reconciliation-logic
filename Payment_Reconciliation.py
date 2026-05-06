def reconcile_payments(bank_statement, internal_records):
    discrepancies = []

    # Comparing the internal records with the bank statement
    for tx_id, amount in internal_records.items():
        # Check if the transaction exists in the bank statement
        if tx_id not in bank_statement:
            discrepancies.append(f"Missing Transaction: {tx_id} (Amount: {amount})")
        
        # Check if the transaction amounts match
        elif bank_statement[tx_id] != amount:
            discrepancies.append(f"Amount Mismatch: {tx_id} (Expected {amount}, Found {bank_statement[tx_id]})")

    return discrepancies

# Sample data for testing the algorithm
bank_data = {'TXN101': 500, 'TXN102': 1200}
my_records = {'TXN101': 500, 'TXN102': 1100, 'TXN103': 300}

# Execute reconciliation and print results
results = reconcile_payments(bank_data, my_records)
print(results)