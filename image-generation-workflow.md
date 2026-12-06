# Image Generation Workflow

## Purpose

A standardized workflow for high-quality AI image generation, designed to improve prompt accuracy, visual consistency, creative originality, and production efficiency.

## 1. Requirement Analysis

- Identify the creative objective.
- Confirm the subject and intended audience.
- Define the image dimensions and aspect ratio.
- Identify mandatory and prohibited elements.
- Review all user-provided reference images.
- Preserve previously confirmed requirements unless explicitly changed.

## 2. Character Identity Control

- Use the designated reference image as the authoritative identity reference.
- Preserve facial anatomy, facial proportions, and recognizable features.
- Maintain natural skin texture and realistic body proportions.
- Separate facial identity from hairstyle, clothing, makeup, and accessories.
- Allow creative styling changes without intentional identity changes.
- Never substitute an unrelated character.

## 3. Visual Design

Define the following elements before generation:

- Subject and pose
- Facial expression
- Hairstyle and hair color
- Clothing and accessories
- Environment and background
- Camera angle and framing
- Lens and depth of field
- Lighting and shadows
- Color palette
- Visual atmosphere
- Artistic direction
- Image resolution and aspect ratio

## 4. Prompt Construction

Construct a complete generation prompt containing:

- Primary creative objective
- Character reference requirements
- Scene description
- Composition and camera specifications
- Lighting specifications
- Styling requirements
- Technical specifications
- Negative constraints

Avoid vague descriptions, contradictory instructions, and unauthorized modifications.

## 5. Mandatory Triple-Pass Quality Control

### Pass 1: Completeness Check

Compare the prompt against every confirmed user requirement. Identify missing details and correct all detected omissions.

### Pass 2: Consistency Check

Check character identity, reference accuracy, visual continuity, proportions, styling, and contradictory instructions.

### Pass 3: Final Validation

Recheck composition, dimensions, technical specifications, prohibited elements, and creative objectives.

If any check fails, revise the prompt and repeat all three checks.

Generation may proceed only after all three checks pass.

## 6. Post-Generation Review

Compare the generated image with the original requirements and reference images.

Evaluate:

- Character resemblance
- Facial and anatomical accuracy
- Composition
- Lighting quality
- Styling accuracy
- Background accuracy
- Text accuracy
- Aspect ratio
- Unwanted elements

Identify visible defects before declaring the result satisfactory.

## 7. Error Correction

When a defect is identified:

1. Identify the specific failure.
2. Determine the likely cause.
3. Revise the relevant instructions.
4. Preserve all unaffected requirements.
5. Repeat the triple-pass quality control.
6. Regenerate and review the result.

Do not repeat an unchanged failed prompt without justification.

## 中文工作流程

1. 完整理解使用者需求。
2. 確認人物與參考圖片。
3. 設計造型、場景、構圖與燈光。
4. 撰寫完整圖片生成指令。
5. 執行第一輪需求完整性檢查。
6. 執行第二輪一致性與衝突檢查。
7. 執行第三輪最終規格檢查。
8. 三輪檢查全部通過後才開始生成。
9. 生成後比對原始需求與參考圖片。
10. 發現錯誤時必須修正指令，再重新檢查與生成。

## Limitations

This workflow is a procedural quality-control framework. It does not guarantee perfect identity preservation or error-free generation. Automated enforcement requires additional software integration.

## License

MIT License.
