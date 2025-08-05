SharePoint Document Processing Project Summary
Project Goal
Convert Word documents from SharePoint to HTML, validate structure, and save results back to SharePoint library.
Two Implementation Approaches
1. Azure Machine Learning Notebooks
Status: Partially explored

✅ Created workspace with credential-based access
❌ SharePoint access not configured
Next Steps: Need SharePoint API access (same requirements as Azure Functions)

2. Azure Functions (Python)
Status: Working prototype

✅ Function deployed and accessible
✅ Successfully extracts first paragraph from Word docs
✅ Power Automate integration working
❌ Direct SharePoint access blocked (Conditional Access Policy)

Current Working Solution
SharePoint → Power Automate → Azure Function → Process → Return Results
Requirements for Admin (Direct SharePoint Access)
Option A: App Registration for Service Principal
Subject: SharePoint API Access for Document Processing

I need an Azure AD App Registration with:

1. App Name: "Document Processing Service"
2. Permissions Required:
   - SharePoint: Sites.ReadWrite.All (Application permission)
   - Microsoft Graph: Sites.ReadWrite.All (Application permission)
3. Access Scope:
   - Site: https://dohainstituteqatar.sharepoint.com/dohainstitute/
   - Libraries: IT/PMO/Project Management
4. Please provide:
   - Client ID
   - Client Secret
   - Tenant ID

Note: This will NOT use my personal account (eyousef@dohainstitute.edu.qa) 
but will be a service account with its own permissions.
Option B: Delegated Permissions for Personal Account
If using my account (eyousef@dohainstitute.edu.qa):
- Need to bypass Conditional Access Policy for Azure Functions
- Or use Certificate-based authentication
- This approach is more complex and less recommended
Technical Challenges to Address
1. Processing Multiple Documents
python# Current: Single document processing
# Needed: Batch processing with results aggregation

results = []
for document in documents:
    result = process_document(document)
    results.append(result)

# Combine results into Excel/HTML report
create_summary_report(results)
2. Saving Results to SharePoint
python# Options:
# A. Via Power Automate (current capability)
# B. Direct API (needs auth solved)
# C. Return to Power Automate for saving

# Power Automate approach:
Function returns → Power Automate receives → Save to SharePoint
3. File Types to Generate

HTML files from Word documents
Excel summary reports
Image extractions
Validation reports

Next Development Steps
Phase 1: Complete Authentication

Get App Registration from admin
Test direct SharePoint access
Implement proper auth in Function

Phase 2: Full Document Processing
python# Pseudo-code structure
def process_sharepoint_folder():
    # 1. List all documents
    documents = sharepoint.get_folder_contents()
    
    # 2. Process each document
    for doc in documents:
        content = sharepoint.download_file(doc)
        html = convert_to_html(content)
        validation = validate_structure(content)
        
        # 3. Save results
        sharepoint.upload_file(html, f"{doc.name}.html")
    
    # 4. Create summary
    create_excel_summary(all_results)
Phase 3: Advanced Features

Structure validation rules
Batch processing optimization
Error handling and retry logic
Progress reporting

Current Code Base
Working Azure Function
python# Location: Azure Function App - file_process_function
# Status: Deployed and working
# URL: https://file-processing-1-aserdmfwfrbhg0bp.westeurope-01.azurewebsites.net/api/file_process_function
Power Automate Flow
Trigger: Manual/Scheduled
1. Get files from SharePoint folder
2. For each file:
   - Get file content
   - Call Azure Function (HTTP POST)
   - Process response
3. Save results (TBD)
Resources Needed

Admin support for App Registration
mammoth library (✅ installed)
Additional libraries for Excel generation (openpyxl, pandas)
SharePoint REST API documentation

Start New Chat With This Context
When starting a new chat, mention:

"SharePoint to HTML conversion project"
"Using Azure Functions with Power Automate"
"Need to implement batch processing and save results back to SharePoint"
"Have working prototype that extracts text from Word docs"
