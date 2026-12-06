Triple-Pass AI Prompt Quality Control

Version: 1.0

Purpose

A reusable quality-control framework designed to improve AI-generated images, videos, music, and creative content by reducing missing requirements, inconsistent references, and technical errors.

Pass 1: Completeness Check

* Identify every explicit user requirement.
* Verify all requested subjects, objects, and environments.
* Confirm dimensions, aspect ratio, duration, and output format.
* Check required and prohibited elements.
* Identify missing information before generation.

Pass 2: Consistency Check

* Detect contradictory instructions.
* Verify character identity and reference consistency.
* Check facial features, body proportions, and visual continuity.
* Distinguish fixed character attributes from customizable styling.
* Prevent unintended changes to approved requirements.

Pass 3: Final Validation

* Review all technical specifications.
* Compare the final prompt against the original request.
* Correct remaining errors and omissions.
* Repeat validation whenever the prompt is modified.
* Proceed only when no known unresolved errors remain.

Generation Workflow

1. Collect user requirements.
2. Draft the complete generation prompt.
3. Perform the completeness check.
4. Perform the consistency check.
5. Perform final validation.
6. Generate the requested content.
7. Evaluate the generated result against the original requirements.
8. Correct identified problems before regeneration.

中文使用說明

本框架適用於 AI 圖片、影片、音樂及其他創作內容。

每次完成生成指令後，必須執行三重品質檢查：

第一重：需求完整性檢查。

第二重：指令一致性與參考素材檢查。

第三重：技術規格與最終目標驗證。

發現任何錯誤或遺漏時，必須先修正並重新檢查，再開始生成。

生成完成後，仍須比對原始需求，避免重複發生相同錯誤。

Limitations

This framework reduces preventable prompt errors but does not guarantee perfect AI-generated results. Human review and iterative improvement remain necessary.

License

MIT License.
