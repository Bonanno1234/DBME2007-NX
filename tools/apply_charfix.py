#!/usr/bin/env python3
"""
DBME2007-NX FullCharFix Patcher (v1.5.2c) — Port By Bonano
Copyright-free utility that patches a user's own legal copy of
Dragon Ball M.U.G.E.N Edition 2007 `chars/` `.cns` files to fix:
  1. Stuck charge-ball / beam Explods when hit-canceled (Super Gogeta + 11 chars).
  2. Training Mode freeze / stuck intro (Mistic Gohan, GOKUSSJ3 + all 59 chars).
  3. Random-only [Statedef 190] intro dispatchers missing fallback state.

Usage:
  python3 tools/apply_charfix.py /path/to/DBME2007/chars [--dry-run]
"""
import argparse
import os
import re
import sys

def patch_cns(path: str, dry_run: bool = False) -> list[str]:
    try:
        raw = open(path, "rb").read()
    except OSError:
        return []
    try:
        text = raw.decode("latin-1")
    except Exception:
        return []

    orig = text
    changes = []
    fname = os.path.basename(path).lower()

    # 1. Universal [Statedef 0] Training Mode CtrlSet safety net
    if re.search(r"(?im)^\s*\[\s*statedef\s+0\s*\]", text) and "FixTrainingCtrl" not in text:
        block = (
            "\n[State 0, FixTrainingCtrl]\n"
            "type = CtrlSet\n"
            "trigger1 = RoundState = 2\n"
            "trigger1 = !ctrl\n"
            "value = 1\n"
        )
        text = re.sub(
            r"(?im)(^\s*\[\s*statedef\s+0\s*\][^\n]*\n(?:(?!^\s*\[)[^\n]*\n)*)",
            r"\1" + block,
            text,
            count=1,
        )
        if text != orig:
            changes.append("FixTrainingCtrl")

    # 2. Super Gogeta (fusion.cns): clean stuck charge ball (ID = 193) when hit-canceled
    if fname == "fusion.cns" and "CleanStuckBall2600" not in text:
        if re.search(r"(?im)^\s*\[\s*statedef\s+-2\s*\]", text):
            clean_block = (
                "\n[State -2, CleanStuckBall2600]\n"
                "type = RemoveExplod\n"
                "trigger1 = StateNo != 2600\n"
                "ID = 193\n"
            )
            text = re.sub(
                r"(?im)(^\s*\[\s*statedef\s+-2\s*\][^\n]*\n(?:(?!^\s*\[)[^\n]*\n)*)",
                r"\1" + clean_block,
                text,
                count=1,
            )
            changes.append("CleanStuckBall2600")

    # 3. GOKUSSJ3 (ssj3.cns): remove jumps to non-existent states 192 / 193 in Statedef 190
    if fname in ("ssj3.cns", "ssj31.cns"):
        new_t = re.sub(r"(?im)^(\s*value\s*=\s*)(?:192|193)(\s*(?:;.*)?)$", r"\g<1>191\2", text)
        if new_t != text:
            text = new_t
            changes.append("SSJ3_Fix190Targets")

    # 4. Stuck-prone Explod blocks (removetime = -1 and bindtime = -1 without removeongethit)
    #    Skip SuperPiccolo's Misc.cns HUD counter (sprite 8000,x).
    if fname != "misc.cns":
        explod_patched = 0
        def _fix_explod(m: re.Match) -> str:
            nonlocal explod_patched
            blk = m.group(0)
            if (
                re.search(r"(?im)^\s*type\s*=\s*explod\b", blk)
                and re.search(r"(?im)^\s*removetime\s*=\s*-1\b", blk)
                and re.search(r"(?im)^\s*bindtime\s*=\s*-1\b", blk)
                and not re.search(r"(?im)^\s*removeongethit\s*=", blk)
            ):
                explod_patched += 1
                return blk.rstrip() + "\nremoveongethit = 1\n\n"
            return blk

        text = re.sub(r"(?ims)^\s*\[\s*state\b[^\]]*\].*?(?=^\s*\[|\Z)", _fix_explod, text)
        if explod_patched:
            changes.append(f"RemoveOnGetHit(x{explod_patched})")

    # 5. Random-only [Statedef 190] dispatchers missing unconditional fallback
    m190 = re.search(r"(?ims)(^\s*\[\s*statedef\s+190\s*\].*?)(?=^\s*\[\s*statedef\b|\Z)", text)
    if m190 and "Fallback191" not in m190.group(1):
        sec = m190.group(1)
        has_random_cs = bool(re.search(r"(?im)type\s*=\s*changestate", sec)) and bool(
            re.search(r"(?im)random\s*[<>]=?", sec)
        )
        has_uncond = bool(re.search(r"(?im)^\s*trigger1\s*=\s*1\s*$", sec))
        if has_random_cs and not has_uncond:
            fb = (
                "\n[State 190, Fallback191]\n"
                "type = ChangeState\n"
                "trigger1 = Time >= 1\n"
                "value = 191\n"
            )
            text = text[: m190.end(1)] + fb + text[m190.end(1) :]
            changes.append("Fallback191")

    if text != orig and not dry_run:
        with open(path, "wb") as f:
            f.write(text.encode("latin-1"))
    return changes


def main() -> int:
    ap = argparse.ArgumentParser(description="Apply DBME2007-NX FullCharFix v1.5.2c to your legal chars/ folder.")
    ap.add_argument("chars_dir", help="Path to your DBME2007 chars/ directory")
    ap.add_argument("--dry-run", action="store_true", help="Scan and report changes without modifying files")
    args = ap.parse_args()

    if not os.path.isdir(args.chars_dir):
        print(f"Error: directory not found: {args.chars_dir}", file=sys.stderr)
        return 1

    patched_files = 0
    for root, _, files in os.walk(args.chars_dir):
        for fn in sorted(files):
            if fn.lower().endswith(".cns"):
                full = os.path.join(root, fn)
                ch = patch_cns(full, dry_run=args.dry_run)
                if ch:
                    patched_files += 1
                    rel = os.path.relpath(full, args.chars_dir)
                    tag = "[DRY-RUN] " if args.dry_run else "[PATCHED] "
                    print(f"{tag}{rel}: {', '.join(ch)}")

    print(f"Done. {'Would patch' if args.dry_run else 'Patched'} {patched_files} .cns file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
