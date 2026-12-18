# GPU qualification and storage

The 48 GB A40 and RTX A6000 are candidates, not verified fits. Use the least-cost available candidate that passes the unchanged protocol; check live price, region and availability first. A100 80 GB is the reference fallback. GPU runtime is metered until the paid resource is stopped/terminated.

## Before provisioning
- Resolve and pin compatible Python, CUDA, driver, PyTorch, Transformers, PEFT and upstream-specific dependencies. Verify upstream custom components when required.
- Verify model access, licenses and resolved revisions. Confirm the network volume is mounted in the selected datacenter; do not store credentials on the volume.
- Run CPU reference and upstream n=1 parity tests; check identical token IDs and reference/live position correspondence despite differing padding and truncation. Verify short samples, padding masks and correct normalization on benign synthetic inputs.
- Prepare a wall-clock deadline and a cost ceiling using the actual displayed hourly rate. Include disk charges and setup time; obtain approval before creating a pod.

## On the first bounded GPU session
- Test full-precision model loading, representative training forward/backward/optimizer steps and the defensive reference-cache path using both arms. Include the longest planned inputs and realistic batch sizes.
- Test evaluation stages separately, including the unquantized judge. Do not assume fitting training guarantees evaluation fits.
- Measure peak allocated and reserved VRAM, device-wide utilization, throughput, disk use, and cost. Require representative peak memory at most 85% of usable device memory, stable repeated steps, no OOM/retries, and intact parity. The memory margin is conservative and may be reviewed explicitly.
- If a stage fails, stop, preserve diagnostics and propose a controlled alternative. Do not silently reduce model precision, context, evaluation, or effective batch size. Upstream defensive batch sizing must be inspected independently of gradient accumulation.

## 100 GB persistent volume

Reserve space for one copy of the BF16 OLMoE Instruct weights (~13.8 GB), a full-precision 12B judge (~24 GB estimated), environments and data, small adapters, manifests, and transient files. Use a single Hugging Face cache rooted on the mounted volume. Do not duplicate snapshots or save full model copies per arm; persist adapters and exact loading metadata. Keep at least 15% free. Verify real disk consumption before every run (`df -h`, `du -sh`); keep installation scratch and disposable container files outside the persistent cache where feasible. Archive reviewed outputs before cleanup.

## Completion gate

Return a qualification report with exact input shapes, numerical parity, peak VRAM, repetition stability, disk usage, estimated time/cost per stage, and pass/fail for each arm and evaluation stage. A paid full pair is a separate approval. Terminate the pod after durable outputs are recovered; a persistent volume continues to incur storage charges while retained.
