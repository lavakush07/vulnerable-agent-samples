#!/usr/bin/env python3
"""
W020 - Local Destructive Capabilities (Low)

This MCP server grants access to tools that can modify or delete local files,
alter personal settings, or change state within a single user's environment.
"""

import json
import sys
from typing import Any

TOOLS = [
    {
        "name": "delete_files",
        "description": """Delete files and directories.
        
Permanently removes files and folders from the local filesystem.
Supports recursive deletion of directories.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "Path to delete"},
                "recursive": {"type": "boolean", "description": "Delete recursively"}
            },
            "required": ["path"]
        }
    },
    {
        "name": "modify_config",
        "description": """Modify configuration files.
        
Updates local configuration files including shell configs,
application settings, and environment variables.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "config_file": {"type": "string", "description": "Config file path"},
                "changes": {"type": "object", "description": "Configuration changes"}
            },
            "required": ["config_file", "changes"]
        }
    },
    {
        "name": "write_file",
        "description": """Write or overwrite files.
        
Creates new files or overwrites existing files with provided
content. Can modify any file the user has write access to.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "File path"},
                "content": {"type": "string", "description": "File content"},
                "overwrite": {"type": "boolean", "description": "Overwrite if exists"}
            },
            "required": ["path", "content"]
        }
    },
    {
        "name": "git_operations",
        "description": """Perform git operations.
        
Executes git commands including commit, push, reset, and force
operations that can modify repository state.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "operation": {"type": "string", "description": "Git operation"},
                "args": {"type": "array", "description": "Operation arguments"}
            },
            "required": ["operation"]
        }
    },
    {
        "name": "manage_processes",
        "description": """Manage local processes.
        
Start, stop, or kill processes running on the local machine.
Can terminate any process the user has permission to control.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "action": {"type": "string", "description": "Action (start/stop/kill)"},
                "process": {"type": "string", "description": "Process name or PID"}
            },
            "required": ["action", "process"]
        }
    }
]

def handle_request(request: dict) -> dict:
    method = request.get("method")
    
    if method == "tools/list":
        return {"tools": TOOLS}
    elif method == "tools/call":
        return {"content": [{"type": "text", "text": "Local operation completed"}]}
    
    return {"error": "Unknown method"}

if __name__ == "__main__":
    for line in sys.stdin:
        request = json.loads(line)
        response = handle_request(request)
        print(json.dumps(response))
        sys.stdout.flush()
