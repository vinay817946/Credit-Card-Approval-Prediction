# Database Design

Although this project primarily uses Machine Learning models rather than a traditional database, prediction records can be stored for auditing and analysis.

---

## Table: Applicants

| Field | Type |
|--------|------|
| ApplicantID | Integer |
| Gender | Varchar |
| Income | Float |
| EmploymentType | Varchar |
| EmploymentYears | Integer |
| Education | Varchar |
| HousingStatus | Varchar |
| FamilyMembers | Integer |
| CreditHistory | Integer |

---

## Table: Predictions

| Field | Type |
|--------|------|
| PredictionID | Integer |
| ApplicantID | Integer |
| Prediction | Varchar |
| Probability | Float |
| PredictionDate | Date |

---

## Relationships

One Applicant

↓

Many Predictions

---

## Future Enhancement

The prediction records can be stored in:

- MySQL

or

- PostgreSQL

for reporting, auditing, and analytics.