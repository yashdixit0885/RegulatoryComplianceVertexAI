# Regulatory Compliance AI

AI-powered regulatory compliance auditing using Vertex AI Gemini.

## What this project does
- compliance_audit.py: Runs a FINRA-focused audit against files in Cloud Storage.
- compliance_crew.py: Supervisor routes docs to Marketing, Trading, or Reporting audits.

## What has been completed
- Google Cloud CLI configured.
- Vertex AI SDK installed (google-cloud-aiplatform).
- Vertex AI auth and ADC flow established.
- Scripts tested from terminal execution.

## Install and setup
1) Install gcloud CLI
   brew install --cask google-cloud-sdk

2) Login and select project
   gcloud auth login
   gcloud config set project regulatory-compliance-ai

3) Configure Application Default Credentials
   gcloud auth application-default login

4) Enable APIs
   gcloud services enable aiplatform.googleapis.com storage.googleapis.com

5) Install Python package
   pip3 install google-cloud-aiplatform

## Bucket setup
Create bucket
   BUCKET_NAME=compliance-vault-regulatory-compliance-ai
   gcloud storage buckets create gs://$BUCKET_NAME --location=us-central1 --uniform-bucket-level-access

Upload files
   gsutil cp FINRA_marketing_rules.pdf gs://$BUCKET_NAME/marketing/
   gsutil cp 1940Act.pdf gs://$BUCKET_NAME/trading/
   gsutil cp RegBI.pdf gs://$BUCKET_NAME/trading/
   gsutil cp SOXAct.pdf gs://$BUCKET_NAME/reporting/
   gsutil cp test_email.txt gs://$BUCKET_NAME/test_cases/
   gsutil cp test_trading_disclosure.txt gs://$BUCKET_NAME/test_cases/
   gsutil cp test_reporting_controls.txt gs://$BUCKET_NAME/test_cases/

For compliance_audit.py expected path
   gsutil cp FINRA_marketing_rules.pdf gs://$BUCKET_NAME/rules/finra_rules.pdf

## Run
- python3 compliance_audit.py
- python3 compliance_crew.py

## Common errors
- DefaultCredentialsError: run gcloud auth application-default login
- Service agents provisioning: wait a few minutes and retry
