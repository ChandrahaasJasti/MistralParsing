import json
import requests
import os

def upload_and_process_invoice(file_path):
    """Upload invoice from file path and make API call to display JSON output"""
    
    # Check if file exists
    if not os.path.exists(file_path):
        error_result = {"error": f"File not found: {file_path}"}
        print(json.dumps(error_result, indent=2))
        return
    
    # API configuration
    url = 'https://api.va.landing.ai/v1/tools/agentic-document-analysis'
    headers = {'Authorization': 'Basic Mmo5eTR3dTZhcGkxeGVjM2k2NWNjOlRPdmNoTHBJWTdNNWEyS25vUWpWZm5zdUVMRG9KRld2'}
  
    field_schema = {
        'type': 'object',
        'properties': {
            'Invoice date': {
                'type': 'string',
                'description': 'Date of the invoice - when the invoice was issued'
            },
            'Payment date': {
                'type': 'string',
                'description': 'Date of the payment - when the payment was made or due'
            },
            'Vendor id': {
                'type': 'string',
                'description': 'GSTIN of the vendor (other party, not Saarathi) - 15 digit alphanumeric code'
            },
            'Vendor name': {
                'type': 'string', 
                'description': 'Person who has initiated the transaction - same as beneficiary name in all invoices'
            },
            'Branch': {
                'type': 'string',
                'description': 'Shipping address branch location state (e.g., Chennai, Mumbai, Eluru)'
            },
            'Invoice type': {
                'type': 'string',
                'description': 'Type of invoice - mentions "proforma invoice" if present, otherwise empty'
            },
            'Base amount': {
                'type': 'string',
                'description': 'Base taxable amount before taxes (excluding CGST, SGST, IGST)'
            },
            'CGST': {
                'type': 'string',
                'description': 'Central Goods and Services Tax amount'
            },
            'SGST': {
                'type': 'string',
                'description': 'State Goods and Services Tax amount'
            },
            'IGST': {
                'type': 'string',
                'description': 'Integrated Goods and Services Tax amount'
            },
            'Total': {
                'type': 'string',
                'description': 'Total invoice amount including all taxes (CGST, SGST, IGST)'
            },
            'Name of the beneficiary': {
                'type': 'string',
                'description': 'Name of the person receiving the money'
            },
            'Beneficiary bank account number': {
                'type': 'string',
                'description': 'Bank account number of the beneficiary'
            },
            'IFSC code': {
                'type': 'string',
                'description': 'Indian Financial System Code - 11-character alphanumeric code for bank branch identification'
            },
            'Bank name': {
                'type': 'string',
                'description': 'Name of the bank where the beneficiary has the account'
            },
        },
        'required': ['Vendor name', 'Total', 'Base amount', 'Name of the beneficiary']
    }
  
    try:
        # Open and read the file
        with open(file_path, 'rb') as f:
            files = {'pdf': f}
            data = {'fields_schema': json.dumps(field_schema)}

            # Make API call
            response = requests.post(url, files=files, data=data, headers=headers, timeout=120)
            response.raise_for_status()

            # Extract and display results
            result_json = response.json()
            extracted_fields = result_json.get('data', {}).get('extracted_schema', {})

            print(json.dumps(extracted_fields, indent=2))

    except Exception as e:
        error_result = {"error": str(e), "file_path": file_path}
        print(json.dumps(error_result, indent=2))

# Example usage:
# upload_and_process_invoice("/path/to/your/invoice.pdf")

upload_and_process_invoice("/home/chandrahaas/codes/SaarathiFinance/DocumentParser/MistralOCR/inv/PI Salam - SDS-25-2-01 30-10-24.pdf")