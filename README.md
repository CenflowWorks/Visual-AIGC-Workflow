# Visual-AIGC-Workflow

Visual-AIGC-Workflow is a local visual AIGC workflow project for image style analysis, visual prompt translation, and structured model testing.

This project explores how local vision-language models can assist with visual style breakdown, prompt generation, and human-reviewed creative workflows.

## Current Status

Version: v0.1
Status: Private prototype / local workflow test

The current workflow has verified that `qwen2.5vl:7b` can be used as a local visual analysis model for rough visual breakdown and first-draft prompt generation.

## Workflow Structure

```text
Visual-AIGC-Workflow/
  workflows/
    visual_prompt_translator_workflow_v0.1.md

  model_tests/
    local_visual_model_test_01_qwen25vl7b.md

  assets/
    model_outputs/
      20260612_output_01_qwen25vl7b_raw.md
```

## Model Roles

### qwen2.5vl:7b

Used as the main local visual analysis model.

Current role:

* Image style analysis
* Character / subject recognition
* Color palette extraction
* Layout and composition description
* First-draft prompt generation

### gemma3:4b

Used as a local text assistant / formatting helper.

Current role:

* Text structuring
* Report formatting
* Prompt template organization
* Workflow documentation support

## Human Review Layer

This workflow is not fully automated.

Final output still requires human review for:

* Visual accuracy
* Style tag correction
* Prompt refinement
* Copyright and asset boundary checks
* Commercial usability

## Asset Boundary

Some input images used during testing are personal purchased or saved reference materials.

These images are only used for local model testing, learning discussion, and workflow validation. They are not included in this repository and should not be used as public portfolio assets or commercial case materials.

Local-only image assets are excluded through `.gitignore`.

## Current Test Case

The first test case evaluates `qwen2.5vl:7b` on a dark purple gothic anime poster-style image.

The test record includes:

* Test prompt
* Raw model output
* Human review
* Model capability assessment
* Copyright and asset boundary note

See:

```text
model_tests/local_visual_model_test_01_qwen25vl7b.md
```

## Project Goal

The long-term goal is to build a reusable Visual Prompt Translator workflow:

```text
Reference image
→ Local visual model rough analysis
→ Human aesthetic and commercial review
→ Refined Chinese / English prompt
→ Reusable workflow case
```
