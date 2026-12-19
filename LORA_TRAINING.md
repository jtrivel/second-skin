# LoRA training · Second Skin style and cast

## Alex · Individual image plan

All [12 numbered outfits](art/design/alex/) are approved. Use MIX for his face and the [three-view sheet](art/design/alex/BODY.png) for build and scale. Keep the sheets outside the training data. Each training example gets one solo image and a matching text file beginning with `ssknalex`. Caption the visible clothing, pose, expression, camera angle, setting and light. Outfit numbers are internal references only.

The eight [V2 singles](art/alex-v2/train/) already explore profiles, laughter, surprise and skepticism. Only one clearly shows Alex from head to toe, and two use the retired racing tee. Keep them separate for review against MIX.

### [First six tests](art/alex-mix/) · Generated for review

| Outfit | Framing | Action and expression |
| --- | --- | --- |
| 01 | Front portrait | Relaxed neutral gaze in window light |
| 03 | Right three-quarter portrait | Crooked smile and raised brow |
| 05 | Right profile | Listening with a raised brow |
| 02 | Full body from the side | Walking, turning to look back |
| 09 | Seated head to toe | Leaning toward a chessboard in concentration |
| 11 | Full body from the front | Slouched against a doorframe, surprised by a message |

Check jaw, nose, brows, hooked forelock and narrow frame before expanding. Aim for roughly 30–38 distinct usable singles in total. Mix in both profiles, high and low views, annoyance, embarrassment, genuine laughter, reaching and bending. Repeat clothes across different actions so a hoodie does not always mean sitting. Reserve unseen combinations for evaluation. Drop near duplicates and inconsistent faces even if that leaves fewer images.

The [pilot folder](art/alex-mix/) has 36 captioned candidates. Compare 013 and 016 for clothed and swimwear proportions. Use 014–015 and 017–018 for profile, reaching, walking and rear views. Images 008–012 cover embarrassment, nervous anticipation, frustration, exhaustion and laughter. The extra left-facing portrait, 007, shows closed eyes, a lifted chin and parted lips. No weights trained.

## Start another chat

> Open jtrivel/second-skin and read LORA_TRAINING.md. Use the Alex individual image plan and the 12 approved outfits. Check dataset progress and identify my checkpoint before training. Leave game development in its own chat.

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

Keep the cel-shaded characters against detailed backgrounds with natural lighting, texture and depth. Use the restored Alex 014–018 as references. Avoid flattening the scenery into poster shapes.

### Review for 019–036

The second [gallery sheet](art/alex-mix/gallery-019-036.jpg) groups poses in 019–024, changes of viewpoint in 025–028, expressions in 029–033 and night lighting in 034–036. Use 027 for pose review. The diagonal view makes the legs look long. Compare standing proportions with BODY. In 030 and 035, a small background figure faces away. Alex is the only prominent face. Review these before training if you want strictly single-person frames.

The full 001–036 ZIP includes the new batch. Extract just one copy of each pair to avoid overweighting 019–036.

## Vanessa · Review before training

[Vanessa gallery and downloads](art/vanessa/) includes three examples per approved outfit. Use the complete archive if available or combine the three numbered batches once. Each PNG pairs with a caption starting with `ssknvanessa`. Keep contact sheets and design boards outside the training folder. No Vanessa weights have been trained.

Compare her face and build with [design A and the three-view reference](art/design/vanessa/). Vanessa is 5′6″ barefoot, one inch shorter than Alex. Compare both on the same ground plane in flat shoes at the same distance from an eye-level camera. Heels can reverse their apparent heights. Check leg length against the reference and use a familiar doorway or counter for scale. A solo portrait cannot establish exact height. Exclude any off-model shots before training.

## Megan · Individual images

[Gallery and downloads](art/megan/) · [Approved wardrobe](art/design/megan/)

Use the combined archive or the three smaller batches once. Pair each PNG with its same-name text file. The first tag is `ssknmegan`. For outfit 01, compare 001, 013 and 025. Add 12 to each outfit number to find its expression study and 24 for the action shot. Check the dimples, freckles, face shape and hair color across all three. Keep the gallery sheets and wardrobe boards out of training. No weights have been trained.
