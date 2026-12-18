# Beyond the Last Token

A controlled extension of [SafeMoE](https://github.com/jaehanwork/SafeMoE) to study whether preserving routing at additional token positions improves safety while maintaining downstream capability.

**Status:** experiment scaffold; CPU unit tests only. The SafeMoE integration, GPU qualification and full experiment have not yet run.

## Start here

1. Read [AGENTS.md](AGENTS.md), [the protocol](docs/protocol.md) and [the GPU qualification checklist](docs/qualification.md).
2. Run the dependency-free reference tests:
   ```sh
   python3 -m unittest discover -s tests -v
   ```
3. Use the pinned upstream revision and the shared [experiment configuration](config/experiment.json) to implement and verify the defensive routing-preservation extension.
4. Complete CPU checks before requesting a bounded GPU qualification run. Do not launch the full experiment until the qualification passes.

The two initial arms are n=1 (original SafeMoE behavior) and n=4 (additional user-instruction positions); the number of router layers is unchanged. Both arms use identical model, task, seed, data, evaluation protocol and regularization coefficient. No claim about comparative safety or capability is made before results exist.

Model caches, local run manifests, credentials and raw evaluation outputs are never committed. Commit only source, tests, reproducibility metadata, and reviewed aggregate results.
