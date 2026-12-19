USE HealthcareDB;
GO

WITH ConditionAnalysis AS (
    SELECT
        Medical_Condition,
        COUNT(*) AS Total_Admissions,
        ROUND(SUM(Billing_Amount), 2) AS Total_Billing,
        ROUND(AVG(Billing_Amount), 2) AS Average_Billing,
        ROUND(AVG(CAST(DATEDIFF(DAY,
            Date_of_Admission,
            Discharge_Date) AS FLOAT)), 2)
            AS Average_Stay_Days
    FROM dbo.cleaned_healthcare_dataset
    GROUP BY Medical_Condition
)

SELECT
    *,
    DENSE_RANK() OVER (
        ORDER BY Total_Billing DESC
    ) AS Billing_Rank,
    DENSE_RANK() OVER (
        ORDER BY Total_Admissions DESC
    ) AS Admission_Rank,
    ROUND(
        100.0 * Total_Billing /
        NULLIF(SUM(Total_Billing) OVER (), 0), 2
    ) AS Billing_Contribution_Percentage
FROM ConditionAnalysis
ORDER BY Billing_Rank;