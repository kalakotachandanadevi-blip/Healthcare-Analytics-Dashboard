USE HealthcareDB;
GO

WITH PatientDemographics AS (
    SELECT
        Gender,
        Billing_Amount,
        CASE
            WHEN Age < 18 THEN 'Under 18'
            WHEN Age BETWEEN 18 AND 30 THEN '18-30'
            WHEN Age BETWEEN 31 AND 45 THEN '31-45'
            WHEN Age BETWEEN 46 AND 60 THEN '46-60'
            WHEN Age BETWEEN 61 AND 75 THEN '61-75'
            WHEN Age > 75 THEN '76+'
            ELSE 'Unknown'
        END AS Age_Group
    FROM dbo.cleaned_healthcare_dataset
)

SELECT
    Age_Group,
    Gender,
    COUNT(*) AS Total_Records,
    ROUND(SUM(Billing_Amount), 2) AS Total_Billing,
    ROUND(AVG(Billing_Amount), 2) AS Average_Billing
FROM PatientDemographics
GROUP BY Age_Group, Gender
ORDER BY Total_Records DESC;