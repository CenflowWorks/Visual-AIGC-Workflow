# Visual Analysis Prompt v0.1

## Purpose

This prompt is used for visual style analysis and AI prompt translation.

It is designed for local vision-language models such as `qwen2.5vl:7b`, and should be used when analyzing reference images for visual breakdown, prompt generation, and human-reviewed AIGC workflows.

---

## Standard Prompt

```text
You are not giving a generic image description.  
You are working as a Visual Prompt Translator for AI image-generation prompt preparation.

Please analyze the uploaded image based only on what is truly visible in the image.

Rules:
1. Describe only visible content. Do not invent brand background, author intention, story setting, or invisible details.
2. Do not use vague words like “cute”, “dreamy”, “beautiful”, or “elegant” as the main analysis unless you explain the visible evidence.
3. If a detail is unclear, write “uncertain” instead of guessing.
4. Pay special attention to:
   - Subject / character appearance
   - Hair color, clothing, facial expression, posture, and overall temperament
   - Composition and visual focus
   - Layout structure
   - Overlaid text and graphic decorations
   - Color palette and color hierarchy
   - Information density
   - Subculture or design style references

Please output the analysis in the following structure:

A. Image type: What kind of visual work is this?

B. Subject / character description:
Describe hair color, facial features, expression, clothing, posture, accessories, and overall temperament.

C. Composition and layout:
Describe subject position, perspective, layering, visual focus, text / graphic overlay style, and information density.

D. Color palette:
List the main colors, secondary colors, and accent colors. Explain where these colors appear in the image.

E. Decorative elements:
List visible decorative elements one by one.

F. Style tags:
Provide 10 Chinese style tags and 10 English style tags. Be specific. Avoid vague or unrelated tags.

G. Chinese AI image prompt:
Write a Chinese prompt that can reproduce the visual style of the image. Do not ask for an identical copy of the original image.

H. English prompt:
Write a natural English prompt suitable for Midjourney, Flux, or Stable Diffusion.

I. Negative prompt:
List visual problems or unwanted outputs to avoid.

J. Uncertain points:
List the 3 most uncertain details in your analysis.
```

---

## Notes

This prompt should be used as a first-pass visual analysis prompt.

The model output should not be treated as final.
Human review is required for:

* visual accuracy
* style tag correction
* prompt refinement
* copyright and asset boundary checks
* commercial usability
