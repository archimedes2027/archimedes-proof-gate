# ARCHIMEDES Public Threat Model

## Objective

The Proof Gate demonstrates a verification boundary between AI-generated
proposals and potential system actions.

## Threats Considered

### Untrusted AI Output

AI models may produce:

- incorrect actions
- unsafe tool requests
- unauthorized operations
- manipulated reasoning paths

The model output is treated as a proposal, not authority.

### Policy Bypass

Threat:

An action attempts to execute outside approved policy.

Response:

- explicit policy evaluation
- deny-by-default behavior
- deterministic refusal

### Packet Tampering

Threat:

An action packet changes after evaluation.

Response:

- canonical serialization
- integrity hashes
- receipt binding

### Confused Authority

Threat:

A model attempts to represent itself as the final decision maker.

Response:

The verifier remains a separate authority boundary.

## Public Limitations

This repository does not provide:

- kernel isolation
- hardware attestation
- production key management
- distributed consensus
- runtime containment

Those belong to higher ARCHIMEDES layers.

## Security Principle

Capability does not equal authorization.

A proposed action must pass a verification boundary before execution.
