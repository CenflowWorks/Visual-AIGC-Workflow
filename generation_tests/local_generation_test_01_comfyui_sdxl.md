# Local Generation Test 01｜ComfyUI + SDXL Base

## Basic Info

* Date: 2026-06-13
* Project: Visual-AIGC-Workflow
* UI / Workflow Tool: ComfyUI Desktop
* Model: Stable Diffusion XL 1.0 Base
* Checkpoint file: `sd_xl_base_1.0.safetensors`
* Model source: Hugging Face official repository `stabilityai/stable-diffusion-xl-base-1.0`
* Local model path:
  `E:\DANNIE'S AI AGENT WORKING CHAINS\Local-Image-Generation\ComfyUI-Installs\ComfyUI\ComfyUI\models\checkpoints\sd_xl_base_1.0.safetensors`

## Test Goal

Confirm that the local ComfyUI + SDXL Base text-to-image workflow can successfully load the model, run sampling, decode the latent image, and generate one image locally.

This is a local generation MVP test, not a final visual-quality test.

## Workflow Nodes Used

* Checkpoint Loader
* CLIP Text Encode for positive prompt
* CLIP Text Encode for negative prompt
* Empty Latent Image
* KSampler
* VAE Decode
* Save Image

## Prompt

Positive prompt:

```text
a silver-haired girl in a gothic black and purple outfit, elegant anime illustration, detailed lace, dark pastel atmosphere, ornate accessories, soft lighting, high detail
```

Negative prompt:

```text
low quality, blurry, bad anatomy, extra fingers, deformed hands, low detail, text, watermark, logo
```

## Generation Settings

* Resolution: 768 × 768
* Batch size: 1
* Steps: 20
* CFG: 6.5 / 8.0（实际节点参数待核对）
* Sampler: euler
* Scheduler: simple
* Denoise: 1.00
* LoRA: none
* ControlNet: none
* Hires / upscale: off

## Result

* Status: Success
* The checkpoint was recognized by ComfyUI.
* The model was loaded successfully.
* The workflow generated the first local image successfully.
* The output image shows a silver-haired gothic-style female character with black-purple clothing, lace details, candles, and dark purple atmosphere.
* No obvious watermark or text appeared in the generated image.
* No obvious runtime error observed.

## Output

* Output image path:
  `E:\DANNIE'S AI AGENT WORKING CHAINS\Local-Image-Generation\outputs\sdxl_base_test_01\20260613_sdxl_base_test_01.png`
* The generated image is stored outside the Git repo.
* Do not copy the generated image into `Visual-AIGC-Workflow` unless it is reviewed and intentionally prepared for public use.

## Notes

This test confirms that the local ComfyUI + SDXL Base generation stack is working.

The image quality is not the main evaluation target for this stage. The key result is that the local text-to-image pipeline can complete the full path:

prompt → CLIP text encoding → latent sampling → VAE decode → image output.

## GitHub / Asset Boundary

* Do not commit SDXL checkpoint files.
* Do not commit large model files.
* Do not commit restricted assets or paid reference images.
* Do not copy checkpoint, model files, or generated images into this Git repo.
* This generated image may be kept local for now.
* Public use should be reviewed later before being added to a portfolio or repository.

## Next Steps

1. Save the ComfyUI workflow as JSON.
2. Record or screenshot the node graph.
3. Create the next test only after this first workflow is safely saved.
4. Do not install LoRA, ControlNet, IPAdapter, AnimateDiff, or extra custom nodes yet.
