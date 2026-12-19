USE HealthcareDB;
GO

WITH MonthlyAdmissions AS (
    SELECT
        FORMAT(Date_of_Admission, 'yyyy-MM') AS Admission_Month,
        COUNT(*) AS Total_Admissions,
        ROUND(SUM(Billing_Amount), 2) AS Total_Billing,
        ROUND(AVG(Billing_Amount), 2) AS Average_Billing
    FROM dbo.cleaned_healthcare_dataset
    GROUP BY FORMAT(Date_of_Admission, 'yyyy-MM')
)

SELECT
    Admission_Month,
    Total_Admissions,
    Total_Billing,
    Average_Billing,
    LAG(Total_Admissions) OVER (
        ORDER BY Admission_Month
    ) AS Previous_Month_Admissions,
    ROUND(
        100.0 * (
            Total_Admissions - LAG(Total_Admissions) OVER (
                ORDER BY Admission_Month
            )
        ) / NULLIF(LAG(Total_Admissions) OVER (
            ORDER BY Admission_Month
        ), 0), 2
    ) AS Monthly_Growth_Percentage
FROM MonthlyAdmissions
ORDER BY Admission_Month;