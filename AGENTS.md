# Agent instructions

## Goal
Implement the controlled 1-versus-4 defensive routing-preservation comparison described in docs/protocol.md. Begin from the official upstream SafeMoE repository at the immutable revision in config/experiment.json. Keep upstream attribution and licensing intact; inspect the license before vendoring or redistributing any upstream code.

## Work order
- Read upstream training, extraction, tokenizer, and evaluation implementations; document exact paths and the resolved artifact revisions.
- Run the local synthetic unit tests. Write an integration parity test for n=1 and a synthetic forward/backward test for n=4; verify gradient flow to the same parameter subset as upstream.
- Implement the position selector and reference-cache interface only after verifying prompt-token alignment. A reference implementation lives in positions.py.
- Produce a diff, tests and a dry-run qualification manifest. Check GPU availability, live hourly price, disk, gated model access, and expected cost before requesting compute.
- Obtain explicit human approval for each paid qualification or experiment. Do not provision, extend, or retry paid runs without approval. Enforce approved wall-clock limits externally; ensure the pod is stopped or terminated even on failure.
- Complete docs/qualification.md before a full pair. Do not quietly change precision, model, sample count, regularization strength, or evaluation to fit memory. Record all exceptions.
- Persist checkpoints, manifests, and aggregate metrics off the ephemeral container before termination. Record exact GPU, environment, commands, revisions, runtime, peak VRAM and actual cost.
- Use only safe synthetic content for development tests; restrict safety evaluation artifacts to approved research access, and export aggregate metrics rather than raw harmful responses.

## Repository hygiene
Never commit keys, SSH credentials, tokens, personal notes, account balances, local budget settings, caches, checkpoints, raw benchmark responses, or generated datasets. Keep local configuration in ignored files. Do not publish preliminary findings without review.
