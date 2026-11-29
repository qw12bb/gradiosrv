# GradioSRV

GradioSRV is a small Gradio service for resampling speech audio. This repository holds the
local server and the issue tracker for the public beta.

- Public beta: https://gradiosrv-beta.netlify.app/
- Local server: `python serve.py`, then open the port it prints (default: 5000)

## Reporting an issue

Reproduce it on the public beta first, then locally, following the steps in the
**GradioSRV Issue Handling for QA Testers and AI Agents** document. QA testers and AI agents
should use the same steps.

Both the beta server and the local server expect a Hugging Face token in the `HF_TOKEN`
environment variable.
