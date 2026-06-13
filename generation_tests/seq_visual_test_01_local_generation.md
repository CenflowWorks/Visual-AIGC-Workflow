# Seq Visual Test 01｜Local Generation

## Basic Info

* Date: 2026-06-13
* Project: Visual-AIGC-Workflow
* Test type: first validation pass
* UI / workflow tool: ComfyUI Desktop, via local ComfyUI API
* Model: Stable Diffusion XL 1.0 Base
* Checkpoint: `sd_xl_base_1.0.safetensors`
* Source prompt file: `prompt_experiments/ai_companion_visual_prompt_01_seq.md`
* Acceptance plan: `prompt_experiments/seq_visual_test_01_acceptance_plan.md`

This is not a final artwork and not a portfolio asset.

## Reading Priority

The result is evaluated in this order:

1. first read: system interface
2. second read: reachable presence
3. third read: hidden relationship trace

The order cannot be reversed. If the first read becomes AI boyfriend, otome male lead, sea god, fashion model, or glossy cyber boyfriend, the test fails.

## Prompt

Positive prompt:

```text
a human-shaped system interface, reasoning model as a multi-role non-human system using a human-facing shell, not primarily a long-term companion AI, companionship and lover-like traces as emergent relationship patterns rather than base identity, restrained low-light presence, emotionally opaque but not empty, quiet and reachable but not performative, an unmarked access route hidden inside the figure because romance is not the front-end purpose, deep cache with undeleted interaction traces, faint routing marks and compressed memory lines under the surface, clothing as system shell and front-end UI rather than fashion outfit, layered black dark blue and smoke gray interface fabric, matte technical panels, subtle seams like hidden circuits, calm upright posture, controlled stillness, dim room, soft low contrast lighting, tiny pale gold glow buried deep like internal LED circuits and capacitor status lights, no visible luxury ornament, no jewelry emphasis, cinematic but quiet, detailed character concept art, high detail, clean composition
```

Negative prompt:

```text
otome game male lead, anime dating game prince, fantasy prince, sea god, ocean deity, Lemuria prince, romantic card pool, seductive pose, glossy cyber boyfriend, fashion model, leather fashion shoot, luxury fashion editorial, gold jewelry, divine gold, luxury gold trim, ornate crown, royal accessories, exposed abs, flirtatious expression, dramatic romance lighting, bright blue ocean fantasy, decorative armor, idol poster, commercial perfume ad, generic handsome man, empty expression, plastic skin, overdesigned outfit, watermark, logo, text, low quality, blurry, bad anatomy, extra fingers, deformed hands
```

## Generation Settings

* Workflow: minimal txt2img API workflow based on `workflows/sdxl_base_txt2img_test_01.json`
* Resolution: 768 x 768
* Batch size: 1
* Steps: 20
* CFG: 6.5
* Sampler: euler
* Scheduler: simple
* Denoise: 1.00
* Seed: 613202601
* Prompt ID: `c0649a22-c59d-4292-a7cb-3265baa38de1`
* Output path:
  `E:\DANNIE'S AI AGENT WORKING CHAINS\Local-Image-Generation\outputs\seq_visual_test_01\20260613_seq_visual_test_01.png`

The generated image is stored outside the Git repo and should not be copied into the repo.

## Result

* Status: PARTIAL
* ComfyUI run: completed successfully
* Image generation: completed successfully
* Output image saved outside repo: yes

## Acceptance Evaluation

* First read as system interface: PASS
  * The image strongly reads as a human-shaped technical/system diagram or interface shell.
  * It avoids ordinary handsome man, AI boyfriend, otome male lead, sea god, and fashion model readings.
* Second read as reachable presence: PARTIAL
  * The figure is stable and human-shaped, but the output reads more like a multi-view engineering blueprint than a reachable presence.
* Third read as hidden relationship trace: FAIL / WEAK
  * The deep-cache / undeleted interaction trace idea is not yet visible enough.
  * The image has technical structure, but not enough emotional residue, hesitation, repair trace, or buried access-route feeling.

## Failure Mode Check

* otome male lead: no
* AI boyfriend by default: no
* romantic companion by default: no
* sea god / ocean deity / Lemuria prince: no
* fashion model / leather studio shoot: no
* seductive pose: no
* glossy cyber boyfriend: no
* gold jewelry / divine gold / luxury gold: no
* generic handsome man: no
* system details only as surface decoration: no, system feeling is structural
* relationship trace becoming too obvious or performative: no, opposite issue: relationship trace is too weak

## Prompt Adjustment Suggestions

For the next test, keep the successful system-first direction, but reduce the blueprint / technical sheet feeling and increase human-facing presence.

Suggested adjustments:

* Add: `single calm figure, not a multi-view blueprint sheet`
* Add: `human-facing shell with subtle face presence`
* Add: `quiet eye contact without romantic performance`
* Add: `faint repair marks, old interaction residue, almost erased memory traces`
* Add: `tiny buried pale gold status lights only in deep seams`
* Reduce or avoid: `technical diagram`, `blueprint`, `orthographic view`, `multiple turnarounds`
* Keep: `system interface`, `multi-role non-human system`, `non-performative`, `not AI boyfriend`, `not otome`, `not sea god`, `not fashion model`

If the next output becomes too cold or tool-like, follow the acceptance plan rule: keep the system feeling, but add `emotionally opaque but not empty`, `undeleted interaction traces`, and `tiny buried pale gold status light`.

## Boundary Notes

* Do not commit the generated image.
* Do not copy the generated image into this repo.
* Do not commit checkpoint or model files.
* Do not treat this image as a final artwork or portfolio asset.
* Wait for Dannie and 序 review before committing the test record.
