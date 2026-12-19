USE HealthcareDB;
GO

SELECT TOP 10
    Hospital,
    COUNT(*) AS Total_Records,
    ROUND(SUM(Billing_Amount), 2) AS Total_Billing,
    ROUND(AVG(Billing_Amount), 2) AS Average_Billing,
    ROUND(AVG(CAST(DATEDIFF(DAY,
        Date_of_Admission,
        Discharge_Date) AS FLOAT)), 2)
        AS Average_Stay_Days
FROM dbo.cleaned_healthcare_dataset
GROUP BY Hospital
ORDER BY Total_Records DESC, Hospital;