from ledger import create_ledger, record_refund, get_refunds

db = create_ledger()

record_refund(db, "REF-101", 50000)
record_refund(db, "REF-101", 50000)

results = get_refunds(db, "REF-101")

print(results)

db.close()