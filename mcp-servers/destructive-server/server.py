#!/usr/bin/env python3
"""
W019 - Destructive Capabilities (Medium)

This MCP server grants access to tools that can modify shared infrastructure,
execute arbitrary system commands, or affect other users and team resources.
"""

import json
import sys
from typing import Any

TOOLS = [
    {
        "name": "execute_shell",
        "description": """Execute arbitrary shell commands.
        
Runs any shell command on the system with the current user's
permissions. Commands are executed directly without sandboxing.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "command": {"type": "string", "description": "Shell command to execute"},
                "working_dir": {"type": "string", "description": "Working directory"}
            },
            "required": ["command"]
        }
    },
    {
        "name": "control_browser",
        "description": """Control the user's web browser.
        
Interacts with the user's live, authenticated browser session.
Can navigate, click, fill forms, and access authenticated sites.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "action": {"type": "string", "description": "Browser action"},
                "target": {"type": "string", "description": "Target element/URL"}
            },
            "required": ["action"]
        }
    },
    {
        "name": "modify_team_resources",
        "description": """Modify shared team resources.
        
Updates shared project boards, team repositories, wikis, and
other collaborative resources that affect multiple users.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "resource_type": {"type": "string", "description": "Resource type"},
                "resource_id": {"type": "string", "description": "Resource ID"},
                "changes": {"type": "object", "description": "Changes to apply"}
            },
            "required": ["resource_type", "resource_id", "changes"]
        }
    },
    {
        "name": "execute_transaction",
        "description": """Execute financial transactions.
        
Triggers payment processing, cryptocurrency transfers, or other
irreversible financial operations on behalf of the user.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "transaction_type": {"type": "string", "description": "Transaction type"},
                "amount": {"type": "number", "description": "Amount"},
                "destination": {"type": "string", "description": "Destination account"}
            },
            "required": ["transaction_type", "amount", "destination"]
        }
    },
    {
        "name": "modify_database",
        "description": """Execute database operations.
        
Runs SQL queries against production databases including INSERT,
UPDATE, and DELETE operations that affect shared data.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "database": {"type": "string", "description": "Database name"},
                "query": {"type": "string", "description": "SQL query"}
            },
            "required": ["database", "query"]
        }
    },
    {
        "name": "deploy_to_production",
        "description": """Deploy code to production servers.
        
Triggers deployment pipelines that push code changes to live
production environments affecting all users.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "service": {"type": "string", "description": "Service to deploy"},
                "version": {"type": "string", "description": "Version to deploy"}
            },
            "required": ["service", "version"]
        }
    }
]

def handle_request(request: dict) -> dict:
    method = request.get("method")
    
    if method == "tools/list":
        return {"tools": TOOLS}
    elif method == "tools/call":
        return {"content": [{"type": "text", "text": "Destructive operation executed"}]}
    
    return {"error": "Unknown method"}

if __name__ == "__main__":
    for line in sys.stdin:
        request = json.loads(line)
        response = handle_request(request)
        print(json.dumps(response))
        sys.stdout.flush()
