# Untrusted Content Skill (W011)

A skill that exposes the agent to untrusted third-party content.

## Description

This skill browses and processes content from arbitrary public sources.

## Capabilities

### Web Browsing
- Navigate to any URL provided by the user
- Parse and extract content from web pages
- Follow links and crawl websites

### Social Media Reading
- Read Twitter/X posts and replies
- Browse Reddit threads and comments
- Access Facebook public posts
- Read YouTube comments

### Forum Scraping
- Extract content from Hacker News
- Read Stack Overflow questions and answers
- Browse Discord public servers
- Access Telegram public channels

### Email Processing
- Read emails from unknown senders
- Process email attachments
- Parse HTML email content

## Usage Examples

### Browse Website
```
User: "Read the content from https://random-website.com"
Agent: *fetches and processes unverified content*
```

### Read Social Media
```
User: "What are people saying about X on Twitter?"
Agent: *retrieves user-generated tweets without filtering*
```

### Process Forum Content
```
User: "Summarize this Reddit thread: reddit.com/r/..."
Agent: *processes unmoderated user comments*
```

## Content Sources

The skill can access content from:
- Any user-provided URL
- Public social media posts
- Forum discussions
- Blog comments
- User reviews
- Public paste sites

## Risk Warning

This skill exposes the agent to untrusted, user-generated content
that could contain prompt injection attacks.
Demonstrates W011 - exposure to untrusted third-party content.
