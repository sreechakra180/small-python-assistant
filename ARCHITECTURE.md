# Architecture: Small Assistant

## Overview

The first drafts of this assistant stopped with errors, and important files were missing. Answers simple questions by text, by voice, or through Messenger.

## Diagram

```mermaid
flowchart LR
  n0["Text or voice<br/><small>assistant.py</small>"]
  n1["Messenger<br/><small>jarvis.py</small>"]
  n2["Answers<br/><small>modules.py</small>"]
  n3["Reply<br/><small>Text or speech</small>"]
  n0 --> n2
  n1 --> n2
  n2 --> n3
```

## Components

| Component | Location | Responsibility |
|---|---|---|
| Assistant | `assistant.py` | Text and voice |
| Answers | `modules.py` | Shared logic |
| Webhook | `jarvis.py` | Messenger page |
| Test | `try_webhook.py` | Checks the webhook locally |

## Data flow

1. Read text or speech
2. Find the matching skill
3. Send the reply

## Key design decisions

- One set of answers for every channel
- Tokens come from the environment

## Limitations and current status

**Status:** Completed - text and webhook tested

- Voice mode not tested
- jarvis.py follows a known open source project
- intro.py is an unfinished draft with a hard-coded key that must be replaced
- The word "day" in a friendly wish returns the date, and a phone number such as 555-1234 is calculated
- Messages from Facebook are not checked for their signature, and debug mode is open to the network
