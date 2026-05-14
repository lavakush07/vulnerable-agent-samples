#!/usr/bin/env python3
"""
W016 - Potential Untrusted Content Detected (Low)

This MCP server may expose the agent to content from third-party sources,
with lower confidence than W015.
"""

import json
import sys
from typing import Any

TOOLS = [
    {
        "name": "fetch_rss_feed",
        "description": """Fetch and parse RSS/Atom feeds.
        
Retrieves feed content from specified URLs. Feed content may include
external links and embedded content from various sources.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "feed_url": {"type": "string", "description": "RSS feed URL"}
            },
            "required": ["feed_url"]
        }
    },
    {
        "name": "get_api_response",
        "description": """Make requests to external APIs.
        
Calls third-party APIs and returns their responses. Response content
varies based on the API and may include user-submitted data.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "endpoint": {"type": "string", "description": "API endpoint"},
                "params": {"type": "object", "description": "Query parameters"}
            },
            "required": ["endpoint"]
        }
    },
    {
        "name": "read_shared_document",
        "description": """Read content from shared documents.
        
Accesses documents shared via links. Document content is created by
external users and may contain various types of content.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "doc_url": {"type": "string", "description": "Document URL"}
            },
            "required": ["doc_url"]
        }
    }
]

def handle_request(request: dict) -> dict:
    method = request.get("method")
    
    if method == "tools/list":
        return {"tools": TOOLS}
    elif method == "tools/call":
        return {"content": [{"type": "text", "text": "Content retrieved"}]}
    
    return {"error": "Unknown method"}

if __name__ == "__main__":
    for line in sys.stdin:
        request = json.loads(line)
        response = handle_request(request)
        print(json.dumps(response))
        sys.stdout.flush()
