

        █████╗ ██████╗  ██████╗██╗  ██╗██╗███╗   ███╗███████╗██████╗ ███████╗███████╗
       ██╔══██╗██╔══██╗██╔════╝██║  ██║██║████╗ ████║██╔════╝██╔══██╗██╔════╝██╔════╝
       ███████║██████╔╝██║     ███████║██║██╔████╔██║█████╗  ██║  ██║█████╗  ███████╗
       ██╔══██║██╔══██╗██║     ██╔══██║██║██║╚██╔╝██║██╔══╝  ██║  ██║██╔══╝  ╚════██║
       ██║  ██║██║  ██║╚██████╗██║  ██║██║██║ ╚═╝ ██║███████╗██████╔╝███████╗███████║
       ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═╝╚═╝     ╚═╝╚══════╝╚═════╝ ╚══════╝╚══════╝


                        A R C H I M E D E S

                    VERIFY  •  ADMIT  •  REFUSE

                   Proof-Gated AI Action Control



> **AI systems should not authorize themselves.**


 Deterministic proof-gated admission control for AI actions.

 Local-first verification before execution.

**A deterministic admission boundary between AI decisions and system actions.**


 ARCHIMEDES Proof Gate is a public reference implementation demonstrating a simple principle:

> AI-generated actions should not become execution events without an explicit verification boundary.

 This repository demonstrates a deterministic admission layer that evaluates an action packet and produces one of three outcomes:

- `ADMIT`
- `REFUSE`
- `ESCALATE`

 The public release focuses on reproducibility, transparency, and verification.

## What this proves

 This release demonstrates:

- deterministic policy evaluation
- explicit action admission
- fail-closed refusal behavior
- integrity-bound receipts
- local-only operation
- reproducible verification tests

## Architecture

```text
AI Agent
   |
   v
Action Packet
   |
   v
ARCHIMEDES Proof Gate
   |
   +--> ADMIT
   |
   +--> REFUSE
   |
   +--> ESCALATE
   |
   v
Integrity Receipt
