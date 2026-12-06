Character Consistency Prompt Template

Version: 1.0

Purpose

A reusable prompt framework for maintaining consistent character identity across AI-generated images and videos while allowing creative variations in styling, environments, and cinematic presentation.

1. Character Reference Lock

Use the designated reference image as the sole authoritative reference for character identity.

Preserve the following attributes:

* Facial identity and facial anatomy.
* Eye shape, size, and spacing.
* Eyebrow shape and facial proportions.
* Nose structure and lip shape.
* Jawline and facial contours.
* Natural skin tone and texture.
* Approved body proportions.

Do not introduce unintended identity changes or facial redesigns.

2. Customizable Styling

The following attributes may be redesigned according to the creative requirements:

* Hairstyle and hair accessories.
* Clothing and fashion styling.
* Earrings, necklaces, and other accessories.
* Makeup.
* Facial expressions.
* Body poses.
* Lighting and environments.
* Camera angles and composition.

Do not automatically copy styling from the character reference unless explicitly requested.

3. Reusable Prompt Template

REFERENCE IMAGE:
[Designated character reference]

IDENTITY LOCK:
Preserve the approved facial identity, facial anatomy, skin tone, and body proportions.

HAIRSTYLE:
[Requested hairstyle]

OUTFIT:
[Requested clothing]

ACCESSORIES:
[Requested accessories]

EXPRESSION:
[Requested facial expression]

POSE:
[Requested body pose]

ENVIRONMENT:
[Requested location and background]

LIGHTING:
[Requested lighting conditions]

CAMERA:
[Camera angle, framing, and lens characteristics]

OUTPUT:
[Aspect ratio, resolution, and visual style]

NEGATIVE CONSTRAINTS:
Avoid unintended identity changes, distorted facial anatomy, incorrect accessories, unwanted styling duplication, and unauthorized changes to approved requirements.

4. Triple-Pass Quality Control

Pass 1: Verify that all user requirements are included.

Pass 2: Check character identity, reference consistency, and conflicting instructions.

Pass 3: Validate technical specifications, creative objectives, and prohibited elements.

Correct identified errors before generation.

5. Post-Generation Review

Compare the generated result with the authorized reference and original requirements.

Document visible inconsistencies and revise the prompt before regeneration.

Do not claim exact identity preservation when the result has not been verified.

中文使用說明

本模板旨在改善 AI 圖片及影片生成過程中的人物一致性問題。

核心原則：

* 鎖定指定人物的五官與臉部特徵。
* 區分固定人物特徵與可變更的造型。
* 根據創作需求重新設計髮型、服裝及配飾。
* 避免擅自改變已確認的人物設定。
* 生成前執行三重品質檢查。
* 生成後比對參考素材與原始需求。
* 尊重人物肖像權、隱私及素材使用授權。

Limitations

Prompt-based identity preservation depends on the capabilities of the selected AI model. This template cannot guarantee exact facial reproduction or perfect visual consistency.

License

MIT License.
