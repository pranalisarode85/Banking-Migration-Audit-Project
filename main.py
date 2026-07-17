'''from etl_audit_engine import ETLAuditEngine

audit = ETLAuditEngine()

audit.load_data()

print(audit.customer_df.head())
print(audit.transaction_df.head())
print(audit.etl_df.head())   #If all 3 datasets are displayed, your class is working.'''
'''
#Then this 
from etl_audit_engine import ETLAuditEngine

audit = ETLAuditEngine()

audit.load_data()

duplicates = audit.check_duplicate_transactions() #O/P:0           T010        C021       2025-02-21                5000          Deposit            Success

#print(duplicates)

#Another Method it will return count instead of rows which is 1

print(
    audit.check_duplicate_transactions()
)

#Null

print(
    audit.check_missing_customer_ids()
)

#Invalid value check
print(
    audit.check_invalid_amounts()
)

#Inactive customer
print(
    audit.check_inactive_customer_transactions()
)


#for unique inactive customer
inactive_txns = audit.check_inactive_customer_transactions()

print("Total inactive customer transactions:")
print(len(inactive_txns))

print("\nUnique inactive customers:")
print(inactive_txns["customer_id"].nunique())

#mismatch

print(
    audit.check_load_mismatches()
)

#Overall Quality check
print(
    audit.calculate_data_quality_score()
)

#ETL Relaibility Score

print(
    audit.calculate_etl_reliability_score()
)


#GenerateData Quality Summary Report
print(
    audit.generate_data_quality_summary()
)


#Generate ETL Audit Report
print(
    audit.generate_etl_audit_report()
)'''


#Final
from etl_audit_engine import ETLAuditEngine

audit = ETLAuditEngine()

audit.load_data()

audit.run_audit()
