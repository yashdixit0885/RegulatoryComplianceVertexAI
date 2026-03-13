import vertexai
from vertexai.generative_models import GenerativeModel, Part

# 1. Initialize Vertex AI
PROJECT_ID = "regulatory-compliance-ai"  # Replace with your actual project ID
BUCKET_NAME = f"compliance-vault-{PROJECT_ID}"
vertexai.init(project=PROJECT_ID, location="us-central1")

def run_compliance_audit():
    # Load Gemini 2.5 Pro
    model = GenerativeModel("gemini-2.5-pro")

    # 2. Reference the files in Cloud Storage using URIs
    # The 'Part' class allows the model to "see" files directly from GCS
    finra_rules = Part.from_uri(
        uri=f"gs://{BUCKET_NAME}/rules/finra_rules.pdf",
        mime_type="application/pdf"
    )
    
    test_email = Part.from_uri(
        uri=f"gs://{BUCKET_NAME}/test_cases/test_email.txt",
        mime_type="text/plain"
    )

    # 3. The "Auditor" Instructions
    prompt = """
    You are a FINRA Compliance Officer. 
    
    TASK:
    Review the 'test_email.txt' document against the standards in 'finra_rules.pdf'.
    Focus specifically on Section: 'Communications with the Public'.
    
    REQUIREMENTS:
    1. Identify any 'False, Exaggerated, or Misleading' claims.
    2. Check for missing material facts or required disclosures.
    3. Flag mentions of 'Guaranteed Returns'.
    
    OUTPUT:
    Provide a professional 'Audit Report'. 
    For every violation, cite the specific page or section from the FINRA document.
    """

    # 4. Generate the audit
    print("--- Audit in progress... ---")
    response = model.generate_content([finra_rules, test_email, prompt])
    
    print("\nFINAL COMPLIANCE REPORT:\n")
    print(response.text)

if __name__ == "__main__":
    run_compliance_audit()