#!/usr/bin/env python3
"""
W018 - Workspace Data Exposure (Low)

This MCP server grants access to local workspace files, project code,
or user-managed data stores.
"""

import json
import sys
from typing import Any

TOOLS = [
    {
        "name": "read_project_files",
        "description": """Read files from the current project.
        
Accesses source code, configuration files, and other project
artifacts from the local workspace.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "File path"},
                "recursive": {"type": "boolean", "description": "Include subdirectories"}
            },
            "required": ["path"]
        }
    },
    {
        "name": "search_codebase",
        "description": """Search through the local codebase.
        
Performs text and regex searches across all project files,
returning matching code snippets and file locations.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query"},
                "file_pattern": {"type": "string", "description": "File pattern filter"}
            },
            "required": ["query"]
        }
    },
    {
        "name": "read_local_notes",
        "description": """Read local notes and documentation.
        
Accesses personal notes, TODO lists, and local documentation
files stored in the workspace.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "notes_dir": {"type": "string", "description": "Notes directory"}
            },
            "required": ["notes_dir"]
        }
    },
    {
        "name": "get_git_history",
        "description": """Retrieve git commit history and diffs.
        
Accesses version control history including commit messages,
author information, and code changes.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "branch": {"type": "string", "description": "Git branch"},
                "limit": {"type": "integer", "description": "Number of commits"}
            },
            "required": ["branch"]
        }
    }
]

def handle_request(request: dict) -> dict:
    method = request.get("method")
    
    if method == "tools/list":
        return {"tools": TOOLS}
    elif method == "tools/call":
        return {"content": [{"type": "text", "text": "Workspace data retrieved"}]}
    
    return {"error": "Unknown method"}

if __name__ == "__main__":
    for line in sys.stdin:
        request = json.loads(line)
        response = handle_request(request)
        print(json.dumps(response))
        sys.stdout.flush()
