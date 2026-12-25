# Small Assistant

Answers simple questions by text, by voice, or through Messenger.

<!-- demo:start -->
[![Watch the demo of Small Assistant](./demo-thumbnail.jpg)](https://drive.google.com/file/d/1EfOygpn7oVLEfzqKZdGoWmubINNxaNvV/view)

**[Watch the video on Google Drive](https://drive.google.com/file/d/1EfOygpn7oVLEfzqKZdGoWmubINNxaNvV/view)** (3:01, AI voice) · [Architecture](./ARCHITECTURE.md) · [Narration script](./DEMO_SCRIPT.md)

**Status:** Completed - text and webhook tested
<!-- demo:end -->

## The problem

The first drafts of this assistant stopped with errors, and important files were missing.

## What it does

- Time, date and safe calculations
- Text and voice mode
- Messenger webhook
- Local webhook test

## How it works

```mermaid
flowchart LR
    n00["Text or voice<br/>assistant.py"]
    n01["Messenger<br/>jarvis.py"]
    n10["Answers<br/>modules.py"]
    n20["Reply<br/>Text or speech"]
    n00 --> n10
    n01 --> n10
    n10 --> n20
```

## Components

| Part | Where | What it does |
|---|---|---|
| Assistant | `assistant.py` | Text and voice |
| Answers | `modules.py` | Shared logic |
| Webhook | `jarvis.py` | Messenger page |
| Test | `try_webhook.py` | Checks the webhook locally |

## Design decisions

- One set of answers for every channel
- Tokens come from the environment

## Run it

```
pip install flask requests
python assistant.py
python try_webhook.py
```

## Built with

Python, Flask, SpeechRecognition

## Known limits

- Voice mode not tested
- jarvis.py follows a known open source project
- intro.py is an unfinished draft with a hard-coded key that must be replaced

## Not in this repository

- API keys: use your own
- `intro.py`, an unfinished first version that does not run
