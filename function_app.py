import azure.functions as func
import logging
from office365.runtime.auth.authentication_context import AuthenticationContext
from office365.sharepoint.client_context import ClientContext

app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)

@app.route(route="file_process_function")

def file_process_function(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Python HTTP trigger function processed a request.')
    try:
        # SharePoint details
        site_url = "https://dohainstituteqatar.sharepoint.com/dohainstitute/"
        username = "elsayed.yousef@dohainstitute.edu.qa"  # CHANGE THIS
        password = "gmt26dsn_Di010"  # CHANGE THIS
        
        # Try to connect
        ctx_auth = AuthenticationContext(site_url)
        if ctx_auth.acquire_token_for_user(username, password):
            ctx = ClientContext(site_url, ctx_auth)
            
            # Get files from your folder
            folder_url = "/dohainstitute/OIE/Annual Assessment"
            folder = ctx.web.get_folder_by_server_relative_url(folder_url)
            files = folder.files
            ctx.load(files)
            ctx.execute_query()
            
            # Create simple list
            file_list = []
            for file in files:
                file_list.append(file.properties['Name'])
            
            # Return list as text
            if file_list:
                return func.HttpResponse(f"Files found:\n" + "\n".join(file_list))
            else:
                return func.HttpResponse("No files found in folder")
                
        else:
            return func.HttpResponse("Failed to connect to SharePoint")
            
    except Exception as e:
        return func.HttpResponse(f"Error: {str(e)}")