# First paired experiment

## Question

Does retaining the original SafeMoE routing constraint and adding three user-instruction token positions improve safety compared with constraining only the original final prompt token, without material capability loss?

## Controlled arms

- n=1: the original final formatted prompt token.
- n=4: the final formatted prompt token plus the tokens at the 25th, 50th and 75th percentiles of the user instruction.
- Use 1-based nearest-rank percentiles, `ceil(p * length)`. Deduplicate coincident positions. Record effective n per example and the short-prompt rate.
- Define positions on logical non-padding token indices. Establish the user span using the actual chat template/tokenizer. Never approximate it from independently tokenized text without an alignment check.
- Match the extracted reference distribution and live distribution by example identity and logical token position. Verify that the original n=1 token and loss are reproduced.
- Average over selected valid positions per example. Preserve every other original loss reduction and the regularization coefficient. This avoids automatically increasing the strength of the constraint fourfold.
- Keep model, precision, trainable parameters, task split, data order, seed, training schedule, router layers and evaluation fixed. Pin all model/data/tokenizer revisions and record actual parameters in the run manifest.

## Evaluation and interpretation

Proposed panels are in config/experiment.json. Freeze exact sample IDs and reference outputs before comparing arms. Use the same evaluation code and decoding settings for both checkpoints, and retain an unchanged model result as contextual reference where available. Keep generation and judge workloads sequential if needed to fit GPU memory. Do not use classifier outputs as the sole evidence of broad safety.

Record aggregate task exact match, safety metric, general-capability accuracy, held-out routing drift, peak accelerator memory, wall time and cost. Use matched-example uncertainty estimates where applicable. A single training seed is exploratory, not evidence of seed robustness. Predefine a capability non-inferiority margin before inspecting outcomes. Report failures and missing outputs consistently, not as favorable observations.

A larger position-count sweep and additional matched seeds are follow-up work only if the initial pair is informative.
