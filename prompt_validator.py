"""
AI Creative Toolkit
Triple-Pass Prompt Validator v1.0
License: MIT
"""

import re
import argparse
from pathlib import Path


REQUIRED_FIELDS = {
    "Subject": ["subject", "主角", "主体", "主體", "人物"],
    "Scene": ["scene", "location", "場景", "场景", "地點"],
    "Style": ["style", "風格", "风格"],
    "Lighting": ["lighting", "燈光", "灯光", "光線"],
    "Composition": ["composition", "camera", "構圖", "构图", "鏡頭"],
    "Aspect Ratio": ["aspect ratio", "比例", "尺寸"],
}


def completeness_check(prompt):
    issues = []
    content = prompt.lower()

    for field, keywords in REQUIRED_FIELDS.items():
        if not any(word.lower() in content for word in keywords):
            issues.append(f"Missing field: {field}")

    return issues


def consistency_check(prompt):
    issues = []

    ratios = set(
        re.findall(r"\b\d+\s*:\s*\d+\b", prompt)
    )

    if len(ratios) > 1:
        issues.append(
            "Multiple ratios detected. Verify intended aspect ratio."
        )

    content = prompt.lower()

    conflicts = [
        ("no background music", "add background music"),
        ("no transitions", "add transitions"),
        ("no full-body shots", "include full-body shots"),
        ("禁止背景音樂", "加入背景音樂"),
        ("禁止轉場", "加入轉場"),
    ]

    for first, second in conflicts:
        if first in content and second in content:
            issues.append(
                f"Potential conflict: {first} / {second}"
            )

    return issues


def final_validation(prompt):
    issues = []

    if len(prompt.strip()) < 50:
        issues.append("Prompt may be too short.")

    if not re.search(r"\b\d+\s*:\s*\d+\b", prompt):
        issues.append("No explicit aspect ratio detected.")

    if re.search(r"\b(TODO|TBD)\b", prompt, re.IGNORECASE):
        issues.append("Unfinished placeholder detected.")

    return issues


def validate_prompt(prompt):
    checks = [
        ("PASS 1: Completeness", completeness_check),
        ("PASS 2: Consistency", consistency_check),
        ("PASS 3: Final Validation", final_validation),
    ]

    total_issues = 0

    print("\nAI Creative Toolkit")
    print("Triple-Pass Quality Control")
    print("=" * 40)

    for name, check in checks:
        issues = check(prompt)
        total_issues += len(issues)

        print(f"\n{name}")

        if issues:
            for issue in issues:
                print(f"[REVIEW] {issue}")
        else:
            print("[PASS] No rule-based issues detected.")

    print("\n" + "=" * 40)

    if total_issues == 0:
        print("RESULT: PASSED RULE-BASED CHECKS")
        print("Manual creative review is still required.")
        return True

    print(f"RESULT: {total_issues} issues require review.")
    return False


def main():
    parser = argparse.ArgumentParser(
        description="Validate an AI visual creation prompt."
    )

    parser.add_argument(
        "file",
        help="Path to a UTF-8 prompt text file."
    )

    args = parser.parse_args()

    try:
        prompt = Path(args.file).read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        parser.exit(2, f"Error: {error}\n")

    passed = validate_prompt(prompt)
    raise SystemExit(0 if passed else 1)


if __name__ == "__main__":
    main()
