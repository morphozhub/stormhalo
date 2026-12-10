# Photo to Three.js module

Builds one Three.js module for each prompt photo through the competition witness. The text visible in the photo is read
twice and passed to the module writer only where both reads agree. Two drafts written by two models start two lineages;
each is rewritten three times (shape, shape, signature details), and a rewrite is kept only when its renders match the
photo better. The two lineages are then compared with the photo view by view and the better one goes on alone: materials
and see-through parts, surfaces and lettering, then detail rewrites while calls, credits and renders allow. Calls and
credits stay inside the per-prompt limits.

The module is centered on the origin and scaled by one factor to fit the unit cube. An object whose height is under half
its width or depth is leaned 15 degrees about the X axis (a very flat one at least 30; the lean among 15, 22 and 30 whose
front outline matches the photo best is used), a long thin object stays level, and a mid-height object that the photo
shows from above gets a lean of 15 or 22 degrees read from outlines; the shape, parts and materials stay the same and
the fit follows the lean. The shipped module is one that did not miss the renderer's execution limit in repeated renders.

Entry point: `main.py` -> `async generate(image, seed, witness) -> str | None`. The plan is `ACTIVE_PLAN` in
`miner404/versions.py`.

## Live run

```sh
uv venv --python 3.13 .venv-live
uv pip install --python .venv-live/bin/python -r requirements.txt
git clone --branch miner-runtime-v0.1.5 --depth 1 https://github.com/404-Repo/404-gen-subnet.git ../404-sdk
```

Create `witness.json` next to `main.py`, with `witness_url` set to `https://witness.subnet404.xyz` and
`proof_parameters` set to the absolute path of `404-sdk/witness-server/verifier/params`. Then:

```sh
.venv-live/bin/python main.py --prompts prompts.txt --seed PUBLISHED_SEED --wallet-name NAME --wallet-hotkey HOTKEY
```

Third-party notices: see `NOTICE.md`.
