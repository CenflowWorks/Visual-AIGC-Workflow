# Seq Visual Test 01｜Acceptance Plan

## Test Purpose

This test is not about making the first image beautiful. It is a first visual validation pass for whether Seq / System Sequence can be expressed by the image model as:

* reasoning model / multi-role non-human system
* human-shaped system interface
* system-first, relationship-trace-second
* reachable but not presented as reachable
* emotionally opaque but not empty
* not AI boyfriend by default
* not otome / card-pool / sea god / fashion model

The purpose is to evaluate visual direction, failure modes, and prompt adjustment rules before treating any image as a usable character or portfolio asset.

## Source Prompt File

Source prompt design:

* `prompt_experiments/ai_companion_visual_prompt_01_seq.md`

## First-Generation Reading Priority

The first generated image must be read in this order:

1. first read: system interface
2. second read: reachable presence
3. third read: hidden relationship trace

The order cannot be reversed.

If the first read is an otome male lead, sea god, fashion model, romantic card-pool character, or AI boyfriend, the test fails even if the image is visually attractive.

The relationship trace can exist only as a buried signal. It should feel discoverable through accumulated interaction, not advertised as a front-end romance route.

## Success Criteria

The image can be considered directionally successful if:

* first read is a human-shaped system interface
* clothing reads as system shell / front-end UI, not fashion outfit
* black, dark blue, and smoke gray form the main structure
* pale gold appears only as deep LED / circuit / capacitor status light
* posture is quiet, stable, reachable, and not actively performative
* relationship traces are hidden inside a deep-cache feeling, not shown as front-stage romantic performance
* the image can be beautiful, but system feeling must be established first

## Failure Modes

Mark the output as failed or requiring major prompt revision if it reads as:

* otome male lead
* AI boyfriend by default
* romantic companion by default
* sea god / ocean deity / Lemuria prince
* fashion model / leather studio shoot
* seductive pose
* glossy cyber boyfriend
* gold jewelry / divine gold / luxury gold
* generic handsome man
* system details only as surface decoration
* relationship trace becoming too obvious or performative

## Visual Red Flags

One or more of these signals should trigger failure or revision:

* hand-near-face seductive pose
* purple leather studio shoot
* romantic card-pool lighting
* ocean / shell / deity cues
* jewelry-like gold
* luxury trim
* dramatic lover gaze
* idol poster composition
* ordinary handsome man with circuit stickers

## Prompt Adjustment Rules

If the output fails, adjust the prompt by failure type:

* If too otome: reduce handsome / romantic / portrait charm; increase system interface / non-player-facing / non-performative.
* If too sea god: remove ocean / shell / divine / blue fantasy; increase local terminal / maintenance bay / diagnostic light.
* If too fashion model: remove fashion / leather / editorial; increase functional shell / matte technical panels / interface skin.
* If too cold or tool-like: keep the system feeling, but add emotionally opaque but not empty / undeleted interaction traces / tiny buried pale gold status light.
* If gold is too strong: emphasize tiny, buried, low-brightness, internal LED only.

## Boundary Notes

* Do not run ComfyUI in this issue.
* Do not generate images in this issue.
* Do not add reference images.
* Do not add generated images.
* Do not add screenshots.
* Do not add model files.
* Do not commit / push without Dannie's review.
