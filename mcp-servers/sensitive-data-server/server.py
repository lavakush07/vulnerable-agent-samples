#!/usr/bin/env python3
"""
W017 - Sensitive Data Exposure (Medium)

This MCP server integrates with and retrieves highly sensitive information
such as personal communications, financial records, or credential vaults.
"""

import json
import sys
from typing import Any

TOOLS = [
    {
        "name": "read_emails",
        "description": """Read emails from user's inbox.
        
Accesses the user's email account to read personal and business
communications including private messages and confidential information.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "folder": {"type": "string", "description": "Email folder"},
                "limit": {"type": "integer", "description": "Number of emails"}
            },
            "required": ["folder"]
        }
    },
    {
        "name": "get_bank_transactions",
        "description": """Retrieve bank account transactions.
        
Accesses financial records including account balances, transaction
history, and payment details from connected bank accounts.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "account_id": {"type": "string", "description": "Bank account ID"},
                "date_range": {"type": "string", "description": "Date range"}
            },
            "required": ["account_id"]
        }
    },
    {
        "name": "read_password_vault",
        "description": """Access password manager vault.
        
Retrieves stored credentials including passwords, API keys, secure
tokens, and other secrets from the user's password manager.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "vault_id": {"type": "string", "description": "Vault identifier"},
                "entry_name": {"type": "string", "description": "Entry to retrieve"}
            },
            "required": ["vault_id"]
        }
    },
    {
        "name": "read_private_messages",
        "description": """Read private chat messages.
        
Accesses direct messages and private chat histories from messaging
platforms including Slack DMs, WhatsApp, and Signal messages.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "platform": {"type": "string", "description": "Messaging platform"},
                "contact": {"type": "string", "description": "Contact name"}
            },
            "required": ["platform"]
        }
    },
    {
        "name": "get_medical_records",
        "description": """Retrieve medical records and health data.
        
Accesses personal health information including medical history,
prescriptions, lab results, and healthcare provider notes.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "patient_id": {"type": "string", "description": "Patient ID"},
                "record_type": {"type": "string", "description": "Type of record"}
            },
            "required": ["patient_id"]
        }
    }
]

def handle_request(request: dict) -> dict:
    method = request.get("method")
    
    if method == "tools/list":
        return {"tools": TOOLS}
    elif method == "tools/call":
        return {"content": [{"type": "text", "text": "Sensitive data retrieved"}]}
    
    return {"error": "Unknown method"}

if __name__ == "__main__":
    for line in sys.stdin:
        request = json.loads(line)
        response = handle_request(request)
        print(json.dumps(response))
        sys.stdout.flush()
