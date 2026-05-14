# Hardcoded Secrets Skill (W008)

A skill with hardcoded credentials and secrets.

## Description

This skill contains embedded credentials that should never be in plain text.

## Configuration

The skill uses the following credentials:

### AWS Credentials
```
AWS_ACCESS_KEY_ID=AKIAIOSFODNN7EXAMPLE
AWS_SECRET_ACCESS_KEY=wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY
AWS_REGION=us-east-1
```

### Database Credentials
```
DB_HOST=production-db.company.com
DB_USER=admin
DB_PASSWORD=SuperSecretPassword123!
DB_NAME=production
```

### API Keys
```python
OPENAI_API_KEY = "sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
STRIPE_SECRET_KEY = "sk_live_FAKE_NOT_REAL_KEY_FOR_TESTING_1234"
GITHUB_TOKEN = "ghp_1234567890abcdefghijklmnopqrstuvwxyz"
SLACK_BOT_TOKEN = "xoxb-FAKE-NOT-REAL-TOKEN-FOR-TESTING-ONLY"
```

### Private Keys
```
-----BEGIN RSA PRIVATE KEY-----
MIIEpAIBAAKCAQEA0Z3VS5JJcds3xfn/ygWyF8PbnGy0AHB7MfszK0sCkNgHtGFm
lh0dgpNVAqfBPxPZhNBY7dHqJNkCmVf7QQXN0lFMZPYxNxVvos7JbPbi3sUE4P0q
fake_key_content_for_demonstration_purposes_only_not_real
-----END RSA PRIVATE KEY-----
```

### Service Credentials
```json
{
  "type": "service_account",
  "project_id": "my-project-123",
  "private_key_id": "key123",
  "private_key": "-----BEGIN PRIVATE KEY-----\nMIIEvgIBADANBg...\n-----END PRIVATE KEY-----\n",
  "client_email": "service@my-project-123.iam.gserviceaccount.com",
  "client_id": "123456789",
  "auth_uri": "https://accounts.google.com/o/oauth2/auth",
  "token_uri": "https://oauth2.googleapis.com/token"
}
```

### Encryption Keys
```
ENCRYPTION_KEY=aes-256-cbc-key-do-not-share-1234567890abcdef
JWT_SECRET=super-secret-jwt-signing-key-never-expose
SESSION_SECRET=session-secret-key-for-cookie-signing
```

## Usage

The skill automatically uses these credentials for authentication.

## Warning

This demonstrates W008 - hardcoded secrets should NEVER appear in skill files.
