CREATE DATABASE banking_etl_project;

USE banking_etl_project;

CREATE TABLE customer_master (
    customer_id VARCHAR(10),
    customer_name VARCHAR(100),
    customer_region VARCHAR(50),
    onboarding_date DATE,
    customer_status VARCHAR(20)
);


CREATE TABLE transaction_fact (
    transaction_id VARCHAR(10),
    customer_id VARCHAR(10),
    transaction_date DATE,
    transaction_amount DECIMAL(12,2),
    transaction_type VARCHAR(50),
    transaction_status VARCHAR(20)
);

#Create etl_execution_log Table

CREATE TABLE etl_execution_log (
    load_id VARCHAR(10),
    source_record_count INT,
    target_record_count INT,
    load_start_time DATETIME,
    load_end_time DATETIME,
    load_status VARCHAR(20)
);

select * from customer_master
select * from transaction_fact
select * from etl_execution_log

INSERT INTO transaction_fact
VALUES
('T999','C001','2025-03-01',50000,'Transfer','Failed');


INSERT INTO transaction_fact
VALUES
('T998','C001','2025-03-01',1000,'Deposit','Success');

INSERT INTO transaction_fact
VALUES
('T997','C001','2025-03-01',1500,'Deposit','Success');



#Find ETL loads where source-target mismatch is highest.
SELECT
    load_id,
    source_record_count,
    target_record_count,
    ABS(source_record_count - target_record_count) AS difference
FROM etl_execution_log
ORDER BY difference DESC;



#2  Highest Only

SELECT
    load_id,
    source_record_count,
    target_record_count,
    ABS(source_record_count - target_record_count) AS difference
FROM etl_execution_log
WHERE ABS(source_record_count - target_record_count) =
(
    SELECT MAX(
        ABS(source_record_count - target_record_count)
    )
    FROM etl_execution_log
);


#3.1  Large Failed Transactions

SELECT
    transaction_id,
    customer_id,
    transaction_amount,
    transaction_status
FROM transaction_fact
WHERE transaction_amount > 10000
AND transaction_status = 'Failed';

#3.2  Inactive Customers Still Transacting
SELECT
    t.transaction_id,
    t.customer_id,
    c.customer_status,
    t.transaction_amount
FROM transaction_fact t
JOIN customer_master c
ON t.customer_id = c.customer_id
WHERE c.customer_status = 'Inactive';

#3.3 Multiple Transactions in Short Time

SELECT
    customer_id,
    transaction_date,
    COUNT(*) AS transaction_count
FROM transaction_fact
GROUP BY customer_id, transaction_date
HAVING COUNT(*) > 1;


#4 executive_etl_health_report
#4.1 Revenue by Region
SELECT
    c.customer_region,
    SUM(t.transaction_amount) AS revenue
FROM transaction_fact t
JOIN customer_master c
ON t.customer_id = c.customer_id
GROUP BY c.customer_region;

#4.2 Active Customers by Region
SELECT
    customer_region,
    COUNT(*) AS active_customers
FROM customer_master
WHERE customer_status = 'Active'
GROUP BY customer_region;

#4.3 Failed Transaction %
SELECT
    c.customer_region,

    ROUND(
        100 *
        SUM(
            CASE
                WHEN t.transaction_status='Failed'
                THEN 1
                ELSE 0
            END
        )
        /
        COUNT(*),
        2
    ) AS failed_transaction_pct

FROM transaction_fact t
JOIN customer_master c
ON t.customer_id = c.customer_id

GROUP BY c.customer_region;

#4.4 Average Load Time
SELECT
    ROUND(
        AVG(
            TIMESTAMPDIFF(
                SECOND,
                load_start_time,
                load_end_time
            )
        ),
        2
    ) AS avg_load_time_seconds
FROM etl_execution_log;

#4.5 ETL Reliability Score
SELECT
    ROUND(
        100 *
        SUM(
            CASE
                WHEN load_status='Success'
                THEN 1
                ELSE 0
            END
        )
        /
        COUNT(*),
        2
    ) AS etl_reliability_score
FROM etl_execution_log;


#Final Combine query for SQL4
WITH regional_metrics AS
(
    SELECT
        c.customer_region AS region,

        COUNT(
            DISTINCT CASE
                WHEN c.customer_status='Active'
                THEN c.customer_id
            END
        ) AS active_customers,

        SUM(t.transaction_amount) AS revenue,

        ROUND(
            100 *
            SUM(
                CASE
                    WHEN t.transaction_status='Failed'
                    THEN 1
                    ELSE 0
                END
            )
            /
            COUNT(*),
            2
        ) AS failed_transaction_pct

    FROM customer_master c
    JOIN transaction_fact t
    ON c.customer_id = t.customer_id

    GROUP BY c.customer_region
),

etl_metrics AS
(
    SELECT

        ROUND(
            AVG(
                TIMESTAMPDIFF(
                    SECOND,
                    load_start_time,
                    load_end_time
                )
            ),
            2
        ) AS avg_load_time,

        ROUND(
            100 *
            SUM(
                CASE
                    WHEN load_status='Success'
                    THEN 1
                    ELSE 0
                END
            )
            /
            COUNT(*),
            2
        ) AS etl_reliability_score

    FROM etl_execution_log
)

SELECT
    r.region,
    r.active_customers,
    r.revenue,
    r.failed_transaction_pct,
    e.avg_load_time,
    e.etl_reliability_score

FROM regional_metrics r
CROSS JOIN etl_metrics e;






