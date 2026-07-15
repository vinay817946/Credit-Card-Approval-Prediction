# Functional Requirements

## Overview

Functional requirements describe what the system should perform.

---

## FR1: User Input

The system shall allow users to enter:

- Gender
- Age
- Income
- Employment Type
- Years Employed
- Housing Status
- Family Members
- Credit History
- Loan Status

---

## FR2: Data Validation

The system shall:

- Check empty fields
- Validate numeric inputs
- Reject invalid entries

---

## FR3: Prediction

The system shall:

- Load trained model
- Perform preprocessing
- Predict approval
- Return Approved or Rejected

---

## FR4: Result Display

The system shall display:

Prediction Result

Approved

or

Rejected

along with confidence score (optional).

---

## FR5: Reset

The system shall clear all entered information.

---

## FR6: Cloud Prediction

The system shall support IBM Watson Machine Learning deployment.

---

## FR7: Logging

The application may store prediction history for future analysis.