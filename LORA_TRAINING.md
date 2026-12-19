# LoRA training · Second Skin style and cast

**Design review in progress.** Start with [Alex proposals](art/design/alex/). Keep multi-view sheets out of training. Defer the earlier training sequence below until character selection and checkpoint identification.

Paused before model identification. No trainer, weights or training run confirmed. This is separate from Ren’Py development.

## Start another chat

> Open jtrivel/second-skin and read LORA_TRAINING.md. Help me train the Second Skin style first, then Alex V2 locally, one beginner-friendly step at a time. Start by identifying my checkpoint. Leave game development in its own chat.

## First step on the Windows PC

Open the ComfyUI models/checkpoints folder in Explorer. Type powershell in the address bar and press Enter. Run this read-only command and share only the resulting hash.

```powershell
(Get-FileHash -LiteralPath ".\v6.safetensors" -Algorithm SHA256).Hash
```

Compare the full hash against a trusted model listing. The filename and 6.46 GB size alone cannot confirm Pony Diffusion V6 XL. If unmatched, check the original download listing. Confirm the style LoRA’s model family, usage terms and activation words separately. No checkpoint upload needed.

## Setup to resume

- ComfyUI Desktop on Windows, likely 11. NVIDIA RTX 2060 Super, 8 GB VRAM, 32 GB RAM. Beginner training locally.
- Goal is a consistent original cel-shaded adult character for ordinary and mature illustrated scenes. Check licensing before commercial use.
- Selected checkpoint v6.safetensors, possibly Pony. Also installed JuggernautXL Ragnarok and Semi-Realistic Blend XL V2 v-pred.
- Current graph shows Archer_style_PDXL at 0.70, 832 × 1216, batch 1, Euler, sgm_uniform, 32 steps, CFG 4.5, FaceDetailer with YOLO. For an initial comparison use a fixed seed, disable detailer and unrelated LoRAs, and test with and without style on the sampler model path.
- [Training data](art/alex-v2/train) has eight PNG and TXT pairs. Trigger **ssknalex**. Aim for about 24 varied views with more full-body shots. Preserve aspect ratios. Avoid flipping directional captions. Exclude multi-view sheets.
- After verification, try Kohya_ss with a compatible checkpoint. Provisional low-memory trial at 768 px, batch 1, FP16, gradient checkpointing, cached latents and U-Net only. Fit on 8 GB is unverified. Close ComfyUI for training. Test a short run before committing to a long one.
- Still needed: verified source and hash, expanded captions and images, trainer setup and configuration, trial checkpoints, importable ComfyUI workflow and fixed-seed comparisons across unfamiliar outfits. Record progress here. Keep weights and local account paths out of Git.

## Agreed training order

The existing Archer LoRA may be a poor match. No controlled comparison has confirmed the cause. Use the approved Alex V2 art as the visual reference. The cast sheet is a draft.

1. Verify the checkpoint as above. Save fixed-seed baseline renders with all adapters off.
2. Prepare 40–60 original standalone illustrations for SecondSkin_Style. Balance faces, adult ages, builds, outfits, shot sizes, group scenes, empty locations and lighting. Avoid repeated Alex portraits. Caption subject and setting separately from the proposed style trigger ssknstyle.
3. Train a style pilot. Compare unfamiliar faces and empty scenery against the baseline. Check linework and shading, unwanted likenesses and recurring clothes. Leave the old Archer adapter off.
4. Train SecondSkin_Alex separately against the same verified base. Compare base, style only, character only and both together with identical prompts and seeds. Adjust one strength at a time.
5. If the combination works, prioritize Vanessa and Megan, then Laura, Jake and Richard as needed. Confirm each design before generating its dataset. No supporting character weights exist yet.
