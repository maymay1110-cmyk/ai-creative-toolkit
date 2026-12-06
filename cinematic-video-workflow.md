# Cinematic Video Generation Workflow

## Purpose

A standardized framework for cinematic AI video production, designed to improve storytelling, character consistency, visual quality, temporal continuity, and prompt reliability.

## 1. Creative Requirement Analysis

- Identify the creative objective.
- Define the target audience.
- Confirm video duration and aspect ratio.
- Identify the intended visual style.
- Review all reference images and videos.
- Identify mandatory and prohibited elements.
- Preserve previously confirmed requirements unless explicitly changed.

## 2. Character Reference Control

- Use the designated reference as the authoritative character identity reference.
- Preserve facial anatomy, recognizable facial features, skin tone, and body proportions.
- Separate facial identity from hairstyle, clothing, makeup, and accessories.
- Maintain character consistency throughout continuous scenes.
- Change styling only when required by the creative direction.
- Prevent unintended identity drift and character substitution.

## 3. Storyboard Development

Define each shot individually:

- Shot number
- Start time and end time
- Shot duration
- Scene location
- Character action
- Facial expression
- Camera angle
- Camera movement
- Shot composition
- Lighting
- Dialogue
- Environmental sound
- Transition method

Ensure that the combined shot durations match the requested total video duration.

## 4. Cinematic Visual Design

Specify:

- Camera framing
- Lens characteristics
- Depth of field
- Camera movement
- Foreground and background separation
- Lighting direction
- Color temperature
- Color grading
- Exposure
- Motion blur
- Environmental atmosphere
- Visual realism

Avoid unnecessary camera movements and visually inconsistent transitions.

## 5. Motion and Temporal Consistency

- Maintain realistic body movement.
- Preserve consistent facial identity between frames.
- Maintain logical object positions.
- Prevent unwanted object appearance or disappearance.
- Maintain environmental continuity.
- Ensure physically plausible interactions.
- Preserve consistent clothing and accessories within continuous scenes.
- Prevent unintended morphing, flickering, and anatomical distortion.

## 6. Audio and Dialogue Control

- Specify the spoken language.
- Define dialogue exactly when required.
- Confirm pronunciation and emotional delivery.
- Ensure dialogue fits the available duration.
- Maintain synchronization between speech and lip movement.
- Specify environmental sounds.
- Specify sound effects.
- Include background music only when requested or appropriate to the confirmed creative direction.
- Do not add unauthorized dialogue or music.

## 7. Video Prompt Construction

A complete video generation prompt should contain:

- Creative objective
- Total duration
- Aspect ratio
- Character reference requirements
- Scene description
- Shot-by-shot timeline
- Character actions
- Camera specifications
- Lighting specifications
- Dialogue and audio requirements
- Motion requirements
- Continuity requirements
- Technical specifications
- Negative constraints

## 8. Mandatory Triple-Pass Quality Control

### Pass 1: Completeness Check

Compare the prompt against every confirmed user requirement.

Verify:

- Character references
- Scene requirements
- Shot count
- Duration
- Dialogue
- Audio
- Visual style
- Mandatory elements
- Prohibited elements

### Pass 2: Consistency Check

Identify contradictions and continuity problems.

Verify:

- Character identity
- Clothing and accessories
- Camera positioning
- Environmental continuity
- Character movement
- Object interactions
- Timeline consistency
- Audio and visual synchronization

### Pass 3: Final Validation

Verify:

- Total video duration
- Individual shot durations
- Aspect ratio
- Technical specifications
- Dialogue feasibility
- Creative objectives
- Platform capabilities
- Negative constraints

If any check fails, revise the prompt and repeat all three checks.

Generation may proceed only after all three checks pass.

## 9. Post-Generation Review

Review the entire generated video from beginning to end.

Evaluate:

- Character resemblance
- Facial consistency
- Anatomical accuracy
- Motion realism
- Scene continuity
- Camera movement
- Lighting consistency
- Dialogue accuracy
- Lip synchronization
- Audio quality
- Video duration
- Unwanted elements

Do not evaluate a video solely from its opening frame or selected screenshots.

## 10. Error Correction

When a defect is identified:

1. Identify the affected shot and timestamp.
2. Describe the visible or audible defect.
3. Determine the likely cause.
4. Revise the relevant prompt instructions.
5. Preserve unaffected requirements.
6. Repeat all three quality-control checks.
7. Regenerate the affected content where supported.
8. Review the complete result again.

Do not repeat an unchanged failed prompt without justification.

## 中文工作流程

1. 完整理解影片創作需求。
2. 確認人物與參考素材。
3. 確認影片長度及畫面比例。
4. 設計完整故事與分鏡。
5. 規劃每個鏡頭的時間、動作及運鏡。
6. 設計燈光、色彩與電影氛圍。
7. 確認台詞、環境音及音效。
8. 撰寫完整影片生成指令。
9. 執行第一輪需求完整性檢查。
10. 執行第二輪一致性與衝突檢查。
11. 執行第三輪最終規格檢查。
12. 三輪檢查全部通過後才開始生成。
13. 完整檢查影片從開頭到結尾的內容。
14. 發現錯誤時定位問題鏡頭及時間。
15. 修正指令後重新執行三重檢查。
16. 重新生成並再次驗證成果。

## Limitations

This workflow is a procedural framework rather than an executable video generation engine.

Actual results depend on the capabilities of the selected AI model and video generation platform.

Perfect character consistency, precise timing, lip synchronization, and error-free generation cannot be guaranteed.

Automated enforcement requires additional software integration.

## License

MIT License.
