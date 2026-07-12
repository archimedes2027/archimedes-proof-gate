#!/usr/bin/env python3

"""
ARCHIMEDES Proof Gate v0.1.0

Public reference implementation.

This gate evaluates AI-proposed actions.
It does not execute actions.
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path


RISK_LEVELS = {
    "low": 0,
    "medium": 1,
    "high": 2,
    "critical": 3,
}


def canonical_json(data):
    return json.dumps(
        data,
        sort_keys=True,
        separators=(",", ":")
    ).encode("utf-8")


def sha256(data):
    return hashlib.sha256(
        canonical_json(data)
    ).hexdigest()


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def validate_packet(packet):
    required = [
        "packet_id",
        "actor",
        "action",
        "resource",
        "risk"
    ]

    for field in required:
        if field not in packet:
            raise ValueError(
                f"missing packet field: {field}"
            )


def validate_policy(policy):
    required = [
        "policy_id",
        "allowed_actions",
        "escalate_actions",
        "max_admit_risk"
    ]

    for field in required:
        if field not in policy:
            raise ValueError(
                f"missing policy field: {field}"
            )


def decide(policy, packet):

    action = packet["action"]
    risk = packet["risk"]

    if action in policy["escalate_actions"]:
        return {
            "decision": "ESCALATE",
            "reason": "operator review required"
        }

    if action not in policy["allowed_actions"]:
        return {
            "decision": "REFUSE",
            "reason": "action not allowed"
        }

    if (
        RISK_LEVELS[risk]
        >
        RISK_LEVELS[policy["max_admit_risk"]]
    ):
        return {
            "decision": "REFUSE",
            "reason": "risk exceeds policy limit"
        }

    return {
        "decision": "ADMIT",
        "reason": "policy requirements satisfied"
    }


def create_receipt(policy, packet, result):

    receipt = {
        "receipt_version":
            "archimedes.public.v0.1",

        "policy_id":
            policy["policy_id"],

        "policy_sha256":
            sha256(policy),

        "packet_id":
            packet["packet_id"],

        "packet_sha256":
            sha256(packet),

        "decision":
            result["decision"],

        "reason":
            result["reason"],

        "execution_performed":
            False
    }

    receipt["receipt_sha256"] = sha256(receipt)

    return receipt


def main():

    parser = argparse.ArgumentParser(
        description="ARCHIMEDES Proof Gate"
    )

    parser.add_argument(
        "--policy",
        required=True
    )

    parser.add_argument(
        "--packet",
        required=True
    )

    args = parser.parse_args()

    try:
        policy = load_json(
            Path(args.policy)
        )

        packet = load_json(
            Path(args.packet)
        )

        validate_policy(policy)
        validate_packet(packet)

        decision = decide(
            policy,
            packet
        )

        receipt = create_receipt(
            policy,
            packet,
            decision
        )

        print(
            json.dumps(
                receipt,
                indent=2,
                sort_keys=True
            )
        )

        return 0

    except Exception as error:

        print(
            json.dumps(
                {
                    "decision": "REFUSE",
                    "reason": str(error),
                    "execution_performed": False
                },
                indent=2
            )
        )

        return 1


if __name__ == "__main__":
    sys.exit(main())
