

def analyze_email(email):

    suspicious_keywords = [
        "urgent",
        "password",
        "verify",
        "suspended",
        "immediately",
        "click here",
        "bank account"
    ]

    risk_score = 0
    detected_keywords = []

    for keyword in suspicious_keywords:
        if keyword in email.lower():
            risk_score += 1
            detected_keywords.append(keyword)

    if risk_score >= 3:
        risk_level = "HIGH RISK"
    elif risk_score >= 1:
        risk_level = "MEDIUM RISK"
    else:
        risk_level = "LOW RISK"

    return {
        "risk_score": risk_score,
        "risk_level": risk_level,
        "detected_keywords": detected_keywords
    }


email = input("Enter the email to analyze: ")

result = analyze_email(email)

print("Risk score:", result["risk_score"])
print("Risk level:", result["risk_level"])
print("Detected keywords:", result["detected_keywords"])
