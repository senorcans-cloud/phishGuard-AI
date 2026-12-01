
from detector import analyze_email

print("=== PhishGuard AI ===")

email = input("Enter the email to analyze: ")

result = analyze_email(email)

print("\n--- Analysis Results ---")
print("Risk score:", result["risk_score"])
print("Risk level:", result["risk_level"])
print("Detected keywords:", result["detected_keywords"])
