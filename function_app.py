import azure.functions as func
import json
import base64
import io
import logging

app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)

@app.route(route="file_process_function")
def file_process_function(req: func.HttpRequest) -> func.HttpResponse:
    try:
        # Get request data
        req_body = req.get_json()
        file_name = req_body.get('fileName', 'Unknown')
        file_content_base64 = req_body.get('fileContent')
        
        # Decode file content
        file_content = base64.b64decode(file_content_base64)
        
        # Debug info
        logging.info(f"Processing file: {file_name}")
        logging.info(f"File size: {len(file_content)} bytes")
        logging.info(f"First 10 bytes: {file_content[:10]}")
        
        # Check file signature
        is_docx = file_content[:2] == b'PK'  # DOCX files start with PK (ZIP signature)
        
        debug_info = f"Filename: {file_name}\n"
        debug_info += f"Ends with .docx: {file_name.lower().endswith('.docx')}\n"
        debug_info += f"Starts with PK: {is_docx}\n"
        debug_info += f"File size: {len(file_content)} bytes\n"
        
        # Try to process as Word document regardless of extension
        if is_docx:  # If it has the DOCX/ZIP signature
            try:
                import mammoth
                
                docx_file = io.BytesIO(file_content)
                result = mammoth.extract_raw_text(docx_file)
                text = result.value
                
                if text:
                    paragraphs = text.strip().split('\n')
                    first_paragraph = ""
                    for para in paragraphs:
                        if para.strip():
                            first_paragraph = para.strip()
                            break
                    
                    if not first_paragraph:
                        first_paragraph = "Document appears to be empty"
                else:
                    first_paragraph = "No text extracted from document"
                    
                debug_info += f"Text extracted successfully\n"
                debug_info += f"First paragraph: {first_paragraph[:100]}...\n"
                
            except ImportError:
                first_paragraph = "Error: mammoth library not installed"
                debug_info += "Mammoth not installed\n"
            except Exception as e:
                first_paragraph = f"Error extracting text: {str(e)}"
                debug_info += f"Extraction error: {str(e)}\n"
        else:
            first_paragraph = "File doesn't have DOCX signature"
        
        # Return with debug info
        response_data = {
            "status": "success",
            "fileName": file_name,
            "firstParagraph": first_paragraph,
            "debugInfo": debug_info
        }
        
        return func.HttpResponse(
            json.dumps(response_data, ensure_ascii=False),
            status_code=200
        )
        
    except Exception as e:
        return func.HttpResponse(
            json.dumps({
                "status": "error",
                "message": str(e)
            }),
            status_code=500
        )