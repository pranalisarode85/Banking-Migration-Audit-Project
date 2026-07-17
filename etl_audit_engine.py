import pandas as pd

'''class ETLAuditEngine:

    def __init__(self):
        pass

    def load_data(self):

        self.customer_df = pd.read_csv(
            "data/customer_master.csv"
        )

        self.transaction_df = pd.read_csv(
            "data/transaction_fact.csv"
        )

        self.etl_df = pd.read_csv(
            "data/etl_execution_log.csv"
        )'''

class ETLAuditEngine:

    def __init__(self):
        pass

    def load_data(self):

        self.customer_df = pd.read_csv(
            "data/customer_master.csv"
        )

        self.transaction_df = pd.read_csv(
            "data/transaction_fact.csv"
        )

        self.etl_df = pd.read_csv(
            "data/etl_execution_log.csv"
        )

    '''def check_duplicate_transactions(self):

        duplicates = self.transaction_df[
            self.transaction_df.duplicated(
                subset=["transaction_id"]
            )
        ]

        return duplicates'''
    

    #Instead of returning rows, return count.
    
    def check_duplicate_transactions(self):

      duplicates = self.transaction_df[
        self.transaction_df.duplicated(
            subset=["transaction_id"]
        )
    ]

      return len(duplicates)
    
    #Null
    
    def check_missing_customer_ids(self):

       missing = self.transaction_df[
        self.transaction_df["customer_id"].isnull()
    ]

       return len(missing)

    def check_invalid_amounts(self):

       invalid = self.transaction_df[
        self.transaction_df["transaction_amount"] <= 0
    ]

       return len(invalid)
    
    #Checking inactive customer
    
    def check_inactive_customer_transactions(self):

      merged_df = pd.merge(
        self.transaction_df,
        self.customer_df,
        on="customer_id",
        how="left"
    )

      inactive_txns = merged_df[
        merged_df["customer_status"] == "Inactive"
    ]

      return len(inactive_txns) #it returns count
    
    ''' def check_inactive_customer_transactions(self):

      merged_df = pd.merge(
        self.transaction_df,
        self.customer_df,
        on="customer_id",
        how="left"
    )

      inactive_txns = merged_df[
        merged_df["customer_status"] == "Inactive"
    ]'''
      

      #return inactive_txns #it returns rows
    #inactive_txns["customer_id"].nunique()  for unique customers.


    #check_load_mismatches()

    def check_load_mismatches(self):

     mismatch = self.etl_df[
        self.etl_df["source_record_count"]
        !=
        self.etl_df["target_record_count"]
    ]

     return len(mismatch)
    
    #To check overall quality score
    
    def calculate_data_quality_score(self):

     errors = (
        self.check_duplicate_transactions()
        +
        self.check_missing_customer_ids()
        +
        self.check_invalid_amounts()
        +
        self.check_inactive_customer_transactions()
    )

     total_records = len(self.transaction_df)

     score = (
        (total_records - errors)
        /
        total_records
    ) * 100

     return round(score,2)


#Calculate ETL Reliability Score

    def calculate_etl_reliability_score(self):

     successful_loads = len(
        self.etl_df[
            self.etl_df["load_status"] == "Success"
        ]
    )

     total_loads = len(self.etl_df)

     score = (
        successful_loads
        /
        total_loads
    ) * 100

     return round(score,2)
    

    #GenerateData Quality Summary Report
 
    def generate_data_quality_summary(self):

     summary = {
        "Metric": [
            "Duplicate Transactions",
            "Missing Customer IDs",
            "Invalid Amounts",
            "Inactive Customer Transactions",
            "Data Quality Score"
        ],

        "Value": [
            self.check_duplicate_transactions(),
            self.check_missing_customer_ids(),
            self.check_invalid_amounts(),
            self.check_inactive_customer_transactions(),
            self.calculate_data_quality_score()
        ]
    }

     summary_df = pd.DataFrame(summary)

     summary_df.to_csv(
        "E:/Banking_ETL_Audit_Project/Reports/data_quality_summary.csv",
        index=False
    )

     return summary_df
    

    #Generate ETL Audit Report

    def generate_etl_audit_report(self):

     total_loads = len(self.etl_df)

     successful_loads = len(
        self.etl_df[
            self.etl_df["load_status"] == "Success"
        ]
     )

     failed_loads = len(
        self.etl_df[
            self.etl_df["load_status"] == "Failed"
        ]
    )

     mismatch_loads = self.check_load_mismatches()

     report = {
        "Metric": [
            "Total Loads",
            "Successful Loads",
            "Failed Loads",
            "Mismatch Loads",
            "ETL Reliability Score"
        ],

        "Value": [
            total_loads,
            successful_loads,
            failed_loads,
            mismatch_loads,
            self.calculate_etl_reliability_score()
        ]
    }

     report_df = pd.DataFrame(report)

     report_df.to_csv(
        "E:/Banking_ETL_Audit_Project/Reports/etl_audit_report.csv",
        index=False
    )

     return report_df


#Final run method
    def run_audit(self):

     print("Data Quality Score:",
          self.calculate_data_quality_score())

     print("ETL Reliability Score:",
          self.calculate_etl_reliability_score())

     self.generate_data_quality_summary()

     self.generate_etl_audit_report()

     print("Audit Completed Successfully")
