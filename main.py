
from ai_detector import analyze_with_ai

print("=== PhishGuard AI ===")

email = input("Enter the email to analyze: ")

try:
    result = analyze_with_ai(email)

    print("\n--- Gemini AI Analysis ---")

    print("Risk score:", result["risk_score"], "/ 100")
    print("Risk level:", result["risk_level"])
    print("Potential phishing:", result["is_phishing"])

    print("\nDetected indicators:")

    for indicator in result["indicators"]:
        print("-", indicator)

    print("\nExplanation:")
    print(result["explanation"])

    if result["risk_score"] > 70:
        print("\nWARNING: HIGH PHISHING RISK")

except (RuntimeError, ValueError) as error:
    print("Analysis failed:", error)

