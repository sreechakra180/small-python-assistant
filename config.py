"""Tokens for the Messenger page. Set them as environment variables; never write them here."""
import os
import secrets

ACCESS_TOKEN = os.environ.get("ACCESS_TOKEN", "")
VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN") or secrets.token_hex(16)  # random when missing, so an empty word is refused
