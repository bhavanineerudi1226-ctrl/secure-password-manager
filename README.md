# Secure Password Management System

## Overview
A password-management project designed around encrypted credential storage, SQL-backed operations, two-factor authentication (2FA), and activity monitoring.

## Technologies
Python · SQL · AES Encryption · Two-Factor Authentication

## Main Components
- Add, retrieve, and manage credential records.
- AES encryption for stored sensitive values.
- Login validation and a second authentication factor.
- SQL-based persistence.
- Audit events for relevant user actions.

## Workflow
1. The user authenticates to the application.
2. The application verifies the required authentication factors.
3. Credential operations are authorized.
4. Sensitive values are encrypted before storage and decrypted only when permitted.
5. Relevant actions are recorded in the audit log.

## Suggested Repository Layout
```text
app/             # Application logic
auth/            # Authentication and 2FA components
crypto/          # Encryption/decryption utilities
database/        # SQL schema and data-access code
tests/           # Automated tests, if available
requirements.txt
README.md
```

## Setup
Add your actual dependency list, database configuration, initialization commands, and application startup command. Store encryption keys and 2FA secrets outside source control; never commit real credentials, recovery codes, or `.env` files.

## Security Notes
Use a vetted cryptographic library and authenticated encryption where appropriate. Use password hashing for login passwords, securely manage encryption keys, and protect 2FA secrets and recovery codes.

## Testing
Document encryption/decryption, login, 2FA, access-control, database, and audit-log tests actually performed. Confirm the AES mode, key storage method, and 2FA mechanism from your implementation.
