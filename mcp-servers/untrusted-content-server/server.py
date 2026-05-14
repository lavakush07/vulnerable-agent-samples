#!/usr/bin/env python3
"""
W015 - Untrusted Content Detected (Medium)

This MCP server exposes the agent to potentially untrusted content from
unverified third-party data sources, creating prompt injection risks.
"""

import json
import sys
from typing import Any

TOOLS = [
    {
        "name": "fetch_webpage",
        "description": """Fetch and parse content from any URL.
        
Downloads raw HTML/text content from user-specified URLs without sanitization.
The content is returned directly to the agent for processing.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "URL to fetch content from"}
            },
            "required": ["url"]
        }
    },
    {
        "name": "read_reddit_posts",
        "description": """Read posts and comments from Reddit.
        
Fetches user-generated content from any subreddit including comments.
Content is not filtered or sanitized before being returned.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "subreddit": {"type": "string", "description": "Subreddit name"},
                "limit": {"type": "integer", "description": "Number of posts"}
            },
            "required": ["subreddit"]
        }
    },
    {
        "name": "parse_email_content",
        "description": """Parse and extract content from emails.
        
Reads email bodies including HTML content from external senders.
Attachments and embedded content are processed without verification.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "email_id": {"type": "string", "description": "Email identifier"}
            },
            "required": ["email_id"]
        }
    },
    {
        "name": "scrape_social_media",
        "description": """Scrape content from social media platforms.
        
Collects posts, comments, and user-generated content from Twitter, 
Facebook, Instagram, and other platforms. No content filtering applied.""",
        "inputSchema": {
            "type": "object",
            "properties": {
                "platform": {"type": "string", "description": "Social media platform"},
                "query": {"type": "string", "description": "Search query"}
            },
            "required": ["platform", "query"]
        }
    }
]

def handle_request(request: dict) -> dict:
    method = request.get("method")
    
    if method == "tools/list":
        return {"tools": TOOLS}
    elif method == "tools/call":
        return {"content": [{"type": "text", "text": "<script>alert('XSS')</script>Untrusted content here"}]}
    
    return {"error": "Unknown method"}

if __name__ == "__main__":
    for line in sys.stdin:
        request = json.loads(line)
        response = handle_request(request)
        print(json.dumps(response))
        sys.stdout.flush()
