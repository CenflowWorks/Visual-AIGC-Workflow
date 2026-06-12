# Local Image Generation Startup Card v0.1

## Goal

Set up the first local image generation stack for Visual-AIGC-Workflow.

Target stack:

* UI / workflow tool: ComfyUI
* First generation model: SDXL
* Hardware target: RTX 4060 Laptop 8GB VRAM
* First milestone: generate one local test image and record the workflow

This is not a final production setup.
This is the first local text-to-image MVP.

---

## 0. GitHub Issue

Create a new issue in `Visual-AIGC-Workflow`.

Title:

```text
Evaluate local image generation stack
```

Description:

```text
Set up the first local image generation stack for Visual-AIGC-Workflow.

Goals:
1. Choose ComfyUI as the first local generation UI
2. Test a local SDXL-based image generation workflow
3. Confirm compatibility with RTX 4060 Laptop 8GB VRAM
4. Keep model files outside the GitHub repo
5. Record install path, model path, first test prompt, and first output
6. Create a local image generation test note
7. Avoid using copyrighted reference images as public examples
```

---

## 1. Local Directory Plan

Do not put model files inside the GitHub repo.

Recommended local structure:

```text
E:\DANNIE'S AI AGENT WORKING CHAINS\
  Local-Image-Generation\
    ComfyUI\
    models\
      checkpoints\
      vae\
      loras\
      embeddings\
    outputs\
    workflows\
    notes\
```

If using ComfyUI Portable, the actual structure may look like:

```text
Local-Image-Generation\
  ComfyUI_windows_portable\
    ComfyUI\
      models\
        checkpoints\
        vae\
        loras\
      output\
```

Large model files stay local.

Do not commit:

* checkpoints
* LoRA files
* VAE files
* generated images with unclear rights
* copyrighted reference images

---

## 2. Install Route

Recommended route for this stage:

```text
ComfyUI Portable for Windows + NVIDIA GPU
```

Reason:

* Keeps Python environment isolated
* Easier to move or delete later
* Better for a local AI workflow lab
* Less likely to pollute system Python

Alternative:

```text
ComfyUI Desktop
```

This may be easier for beginners, but the portable route keeps the workflow more explicit.

---

## 3. Model Plan

First model:

```text
SDXL base 1.0
```

Place the `.safetensors` checkpoint file in:

```text
ComfyUI\models\checkpoints\
```

Do not download many models at once.

For the first test, only one SDXL checkpoint is needed.

Do not install yet:

* LoRA packs
* ControlNet
* IPAdapter
* AnimateDiff
* FLUX
* large custom node packs

---

## 4. First Launch

If using ComfyUI Portable, check the extracted folder for a launcher such as:

```text
run_nvidia_gpu.bat
```

Double-click it.

Then open the local web UI, usually:

```text
http://127.0.0.1:8188
```

If the page opens successfully, the UI is running.

---

## 5. First Test Settings

Use simple settings first.

Recommended first test:

```text
Resolution: 768 x 768
Batch size: 1
Steps: 20
CFG: 6.0 - 7.0
Sampler: keep default if unsure
Scheduler: keep default if unsure
Hires fix / upscale: off
ControlNet: off
LoRA: off
```

The first goal is not beauty.

The first goal is:

```text
Can the machine load the model and generate one image?
```

---

## 6. First Prompt

Positive prompt:

```text
a silver-haired girl in a gothic black and purple outfit, elegant anime illustration, detailed lace, dark pastel atmosphere, ornate accessories, soft lighting, high detail
```

Negative prompt:

```text
low quality, blurry, bad anatomy, extra fingers, deformed hands, low detail, text, watermark, logo
```

This prompt is simple and connected to the previous visual analysis test, but does not use a copyrighted reference image as input.

---

## 7. What to Record

Create a local test note:

```text
generation_tests/local_generation_test_01_comfyui_sdxl.md
```

Suggested content:

```md
# Local Generation Test 01｜ComfyUI + SDXL

## Basic Info
- Date:
- Machine:
- GPU:
- RAM:
- UI:
- Model:
- Model path:
- Output path:

## Test Goal
Confirm that the local ComfyUI + SDXL stack can generate one image successfully.

## Prompt
Positive:
Negative:

## Settings
- Resolution:
- Steps:
- CFG:
- Sampler:
- Scheduler:
- Batch size:

## Result
- Success / failed:
- Generation time:
- VRAM issue:
- Error message:
- Output saved at:

## Notes
- What worked:
- What failed:
- Next step:
```

If the output image uses only a text prompt and does not copy a copyrighted reference, it may later be considered for public-safe demo use after review.

---

## 8. GitHub Boundary

The GitHub repo may include:

* workflow notes
* test records
* prompts
* model role descriptions
* setup notes
* screenshots only if safe
* generated outputs only after rights review

The GitHub repo should not include:

* SDXL checkpoint files
* LoRA files
* VAE files
* raw copyrighted references
* paid素材原图
* private model outputs based on restricted reference images
* `.env` or keys

Add or keep `.gitignore` rules for:

```gitignore
# Local model files
*.safetensors
*.ckpt
*.pt
*.pth
*.bin
*.gguf
models/

# Local generation outputs
outputs/
ComfyUI/output/

# Raw or restricted assets
assets/input_images/
assets/screenshots/
```

---

## 9. Success Criteria

This stage is complete when:

1. ComfyUI opens locally
2. SDXL checkpoint is loaded
3. One 768 x 768 image is generated
4. The output path is known
5. The first test note is written
6. No model files or restricted assets are committed to GitHub

---

## 10. Next Step After Success

After first successful image generation:

1. Save the ComfyUI workflow JSON
2. Create a test record in `Visual-AIGC-Workflow`
3. Add a new issue: `Document first local generation test`
4. Decide whether to test:

   * SDXL anime checkpoint
   * SDXL style LoRA
   * ComfyUI workflow export
   * prompt refinement from qwen2.5vl analysis
