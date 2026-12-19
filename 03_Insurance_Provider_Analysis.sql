USE HealthcareDB;
GO

SELECT
    Insurance_Provider,
    COUNT(*) AS Total_Records,
    ROUND(SUM(Billing_Amount), 2) AS Total_Billing,
    ROUND(AVG(Billing_Amount), 2) AS Average_Billing,
    ROUND(AVG(CAST(DATEDIFF(DAY,
        Date_of_Admission,
        Discharge_Date) AS FLOAT)), 2)
        AS Average_Stay_Days
FROM dbo.cleaned_healthcare_dataset
GROUP BY Insurance_Provider
ORDER BY Total_Records DESC;