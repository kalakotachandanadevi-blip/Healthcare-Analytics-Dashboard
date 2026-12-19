USE HealthcareDB;
GO

SELECT
    COUNT(*) AS Total_Patient_Records,
    ROUND(AVG(CAST(Age AS FLOAT)), 2) AS Average_Age,
    ROUND(SUM(Billing_Amount), 2) AS Total_Billing,
    ROUND(AVG(Billing_Amount), 2) AS Average_Billing,
    ROUND(AVG(CAST(DATEDIFF(DAY,
        Date_of_Admission,
        Discharge_Date) AS FLOAT)), 2)
        AS Average_Stay_Days
FROM dbo.cleaned_healthcare_dataset;