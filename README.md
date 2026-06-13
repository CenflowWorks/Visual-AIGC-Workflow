# Visual-AIGC-Workflow

Visual-AIGC-Workflow is a visual AIGC workflow project for image style analysis, prompt translation, local image generation, and workflow documentation.

The project is organized as a safe, reviewable record of how visual ideas move from reference analysis and prompt design into local generation tests. It is not a model storage repository and does not include local checkpoints, generated images, paid assets, or restricted reference material.

## Current Status

Version: v0.1

v0.1 has completed the first local ComfyUI + SDXL Base text-to-image MVP test. This verifies that the local generation stack can load SDXL Base, run a basic text-to-image workflow, and produce one local image.

This stage is focused on workflow validation and documentation, not final visual quality.

## First Completed Workflow

Local Generation Test 01 documents the first ComfyUI Desktop + SDXL Base generation run.

Files:

* [Local generation test record](generation_tests/local_generation_test_01_comfyui_sdxl.md)
* [ComfyUI workflow JSON](workflows/sdxl_base_txt2img_test_01.json)

The generated image is kept outside this repository. The SDXL checkpoint is also stored outside this repository.

## Tools Used

* ComfyUI Desktop
* Stable Diffusion XL 1.0 Base
* Git / GitHub
* Codex-assisted documentation workflow

## Repository Structure

```text
Visual-AIGC-Workflow/
  generation_tests/
    local_generation_test_01_comfyui_sdxl.md

  workflows/
    sdxl_base_txt2img_test_01.json
    local_image_generation_startup_card_v0.1.md
    visual_prompt_translator_workflow_v0.1.md

  model_tests/
    local_visual_model_test_01_qwen25vl7b.md

  prompts/
    visual_analysis_prompt_v0.1.md

  assets/
    model_outputs/
```

## Local-Only Boundary

This repository is for workflow documentation and public-safe project records.

Do not commit:

* model checkpoints or large model files
* generated images
* paid or restricted assets
* private reference images
* local runtime outputs

Excluded file types and folders are tracked in `.gitignore`, including model extensions such as `.safetensors`, `.ckpt`, `.pt`, `.pth`, `.bin`, `.gguf`, plus local output folders.

## Project Direction

The long-term goal is to build a reusable visual AIGC workflow that can support:

* image style analysis
* visual prompt refinement
* prompt translation between visual language and generation language
* local image generation tests
* public-safe case study documentation
* portfolio-ready workflow evidence after review

## Next Planned Work

* refine visual prompts for clearer style control
* document saved ComfyUI workflows
* create a public-safe case study template
* run future model and style tests only after review
