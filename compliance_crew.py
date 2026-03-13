import vertexai
from vertexai.generative_models import GenerativeModel, Part

# Replace with your actual details
PROJECT_ID = "regulatory-compliance-ai"
BUCKET_NAME = f"compliance-vault-{PROJECT_ID}"
vertexai.init(project=PROJECT_ID, location="us-central1")

# Use Gemini 2.5 Pro for its high-reasoning 'Adaptive Thinking'
MODEL_NAME = "gemini-2.5-pro"

class ComplianceCrew:
    def __init__(self):
        self.model = GenerativeModel(MODEL_NAME)

    def run_audit(self, doc_uri, rules_uri, specialist_name):
        """The core auditing logic for all specialist agents."""
        print(f"--- {specialist_name} Agent: Auditing Document... ---")
        
        doc = Part.from_uri(uri=doc_uri, mime_type="text/plain")
        rules = Part.from_uri(uri=rules_uri, mime_type="application/pdf")
        
        prompt = f"""
        You are the {specialist_name} Compliance Officer.
        
        TASK:
        Audit the document against the attached regulation.
        1. List every potential violation.
        2. Cite the specific Page and Section from the PDF.
        3. Assign a Risk Level (High, Medium, Low).
        """
        
        response = self.model.generate_content([doc, rules, prompt])
        return response.text

    def supervisor_route(self, incoming_doc_uri):
        """Supervisor identifies the context and routes to the right agent."""
        doc = Part.from_uri(uri=incoming_doc_uri, mime_type="text/plain")
        
        # Step 1: Supervisor Analysis (Thinking)
        triage_prompt = """
        Analyze this document. 
        If it's an ad or email to clients, classify as 'MARKETING'.
        If it's a trade log or client disclosure, classify as 'TRADING'.
        If it's a balance sheet or internal control document, classify as 'REPORTING'.
        Only respond with the classification word.
        """
        
        doc_class = self.model.generate_content([doc, triage_prompt]).text.strip().upper()
        print(f"Supervisor: Document identified as {doc_class}.")

        # Step 2: Routing Logic
        if "MARKETING" in doc_class:
            return self.run_audit(incoming_doc_uri, f"gs://{BUCKET_NAME}/marketing/FINRA_marketing_rules.pdf", "Marketing")
        elif "TRADING" in doc_class:
            return self.run_audit(incoming_doc_uri, [f"gs://{BUCKET_NAME}/trading/1940Act.pdf", f"gs://{BUCKET_NAME}/trading/RegBI.pdf"], "Money Management")
        elif "REPORTING" in doc_class:
            return self.run_audit(incoming_doc_uri, f"gs://{BUCKET_NAME}/reporting/SOXAct.pdf", "Financial Reporting")
        else:
            return "Supervisor Error: Document type could not be categorized."

# Execution
if __name__ == "__main__":
    crew = ComplianceCrew()
    # Replace with the path to a trade log or marketing email in your bucket
    report = crew.supervisor_route(f"gs://{BUCKET_NAME}/test_cases/test_reporting_controls.txt")
    print("\nCREW AUDIT SUMMARY:\n")
    print(report)