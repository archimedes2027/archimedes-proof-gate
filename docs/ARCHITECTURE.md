# Public Reference Architecture

## Purpose

The public Proof Gate demonstrates the admission boundary between an AI
proposal and a system action.

## Data Flow

## Trust Model

The AI model is not the authority.

The action proposal is treated as untrusted input.

The verifier evaluates:

- packet structure
- policy rules
- risk limits
- escalation requirements

## Determinism

Identical canonical inputs must produce identical decisions and receipts.

## Execution Boundary

The public Proof Gate evaluates decisions only.

It does not:

- execute commands
- open network connections
- modify external systems
- perform autonomous actions

Execution enforcement belongs to higher ARCHIMEDES layers.
