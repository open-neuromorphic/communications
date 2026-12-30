#!/usr/bin/env python3
from __future__ import annotations

import argparse
from collections import defaultdict
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time

SCRIPT_DIR = Path(__file__).resolve().parent
TMP_DIR = SCRIPT_DIR / "tmp"

EXCLUDE_DIRS = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    "node_modules",
    ".idea",
    ".vscode",
    "tmp",
}

EXCLUDE_FILES = {
    ".DS_Store",
    ".env",
    "LICENSE",
    "files.txt",
    "diff.txt",
    "context.txt",
    "create_report.py",
    "gen.py",
    "gen_test.py",
    "updates.py",
    "repository_report.md",
}

BUNDLE_FILE_RE = re.compile(r"^onm_communications_.*_bundle.*\.(?:md|txt|json)$", re.IGNORECASE)

EXCLUDE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp",
    ".gif",
    ".svg",
    ".ico",
    ".pdf",
    ".mp4",
    ".lock",
}

INCLUDE_EXTENSIONS = {
    ".md",
    ".py",
    ".sh",
    ".toml",
    ".json",
    ".yaml",
    ".yml",
    ".txt",
}

GOVERNANCE_PATHS = (
    "docs/ONM-Organisational-Charter.md",
    "CODE_OF_CONDUCT.md",
    "README.md",
    "docs/README.md",
    "docs/policies/",
    "docs/hosted_projects/",
    "docs/sponsorships/",
)


def _style(text: str, code: str, enabled: bool) -> str:
    return f"\033[{code}m{text}\033[0m" if enabled else text


def copy_file_to_clipboard(file_path: Path) -> tuple[bool, str]:
    if not sys.platform.startswith("linux"):
        return False, f"unsupported platform: {sys.platform}"
    uri = f"{file_path.resolve().as_uri()}\r\n".encode("utf-8")
    wl, x11 = bool(os.environ.get("WAYLAND_DISPLAY")), bool(os.environ.get("DISPLAY"))
    cmds: list[tuple[list[str], str]] = []
    if wl and shutil.which("wl-copy"):
        cmds.append((["wl-copy", "--type", "text/uri-list"], "wl-copy"))
    if x11 and shutil.which("xclip"):
        cmds.append((["xclip", "-selection", "clipboard", "-t", "text/uri-list", "-i"], "xclip"))
    if not cmds:
        if not wl and not x11:
            return False, "no display server (WAYLAND_DISPLAY/DISPLAY)"
        return False, f"install {'wl-clipboard' if wl else 'xclip'}"
    err = "unknown error"
    for cmd, lbl in cmds:
        try:
            r = subprocess.run(cmd, input=uri, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=10, check=False)
            if r.returncode == 0:
                return True, lbl
            err = f"{lbl} exited with code {r.returncode}"
        except Exception as exc:
            err = f"{lbl} failed ({exc})"
    return False, err


def get_language(ext: str) -> str:
    mapping = {
        "py": "python",
        "sh": "bash",
        "md": "markdown",
        "yml": "yaml",
        "txt": "text",
    }
    cleaned = ext.lower().strip(".")
    return mapping.get(cleaned, cleaned)


def make_fence(content: str) -> str:
    runs = re.findall(r"`+", content)
    max_len = max((len(r) for r in runs), default=0)
    return "`" * max(3, max_len + 1)


def get_unignored_files(root_dir: Path) -> set[str] | None:
    """Tracked files plus untracked ones that .gitignore does not exclude; None if root_dir is not a git checkout."""
    if not (root_dir / ".git").exists():
        return None
    try:
        res = subprocess.run(
            ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
            capture_output=True,
            cwd=root_dir,
        )
        error = os.fsdecode(res.stderr).strip() if res.returncode != 0 else None
    except OSError as e:
        error = str(e)
    if error is not None:
        sys.exit(f"Error: cannot list the files ignored by git: {error}")
    return {os.fsdecode(name) for name in res.stdout.split(b"\0") if name}


def get_changed_files_since(git_ref: str) -> set[str]:
    changed: set[str] = set()
    try:
        ref_lower = git_ref.lower()
        if ref_lower in ("dirty", "uncommitted", "wip"):
            cmd = ["git", "diff", "--name-only", "HEAD"]
        elif ref_lower == "yesterday":
            cmd = ["git", "log", "--since=24 hours ago", "--name-only", "--pretty=format:"]
        else:
            cmd = ["git", "diff", "--name-only", git_ref, "HEAD"]
        res = subprocess.run(cmd, capture_output=True, text=True, cwd=SCRIPT_DIR)
        if res.returncode != 0:
            sys.exit(f"Error: --since {git_ref}: {res.stderr.strip()}")
        changed.update(line.strip() for line in res.stdout.splitlines() if line.strip())
        status_res = subprocess.run(
            ["git", "status", "--porcelain", "-uall"],
            capture_output=True,
            text=True,
            cwd=SCRIPT_DIR,
        )
        if status_res.returncode == 0:
            for line in status_res.stdout.splitlines():
                if len(line) > 3:
                    path_part = line[3:].strip().strip('"')
                    if " -> " in path_part:
                        path_part = path_part.split(" -> ")[-1].strip('"')
                    changed.add(path_part)
    except Exception as e:
        print(f"Warning: Failed to fetch diff for '--since {git_ref}': {e}", file=sys.stderr)
    return changed


def _match_scope(rel_path: str, scope: str) -> bool:
    if scope == "all":
        return True
    if scope == "governance":
        return rel_path in GOVERNANCE_PATHS or rel_path.startswith(GOVERNANCE_PATHS)
    if scope == "initiatives":
        return rel_path.startswith("docs/initiatives/") or rel_path == "docs/README.md"
    if scope == "github":
        return rel_path.startswith(".github/") or rel_path == "README.md"
    return True


def is_in_scope(rel_path: str, scopes: list[str]) -> bool:
    return any(_match_scope(rel_path, s) for s in scopes)


def collect_diagnostics() -> dict:
    diag: dict = {"branch": None, "commit": None, "dirty_count": 0}
    try:
        br = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=SCRIPT_DIR, capture_output=True, text=True, timeout=5, check=False)
        if br.returncode == 0:
            diag["branch"] = br.stdout.strip()
        sha = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=SCRIPT_DIR, capture_output=True, text=True, timeout=5, check=False)
        if sha.returncode == 0:
            diag["commit"] = sha.stdout.strip()
        st = subprocess.run(["git", "status", "--porcelain"], cwd=SCRIPT_DIR, capture_output=True, text=True, timeout=5, check=False)
        if st.returncode == 0:
            diag["dirty_count"] = sum(1 for ln in st.stdout.splitlines() if ln.strip())
    except Exception:
        pass

    policies = sorted(p.name for p in (SCRIPT_DIR / "docs" / "policies").glob("*.md")) if (SCRIPT_DIR / "docs" / "policies").is_dir() else []
    sponsorships = sorted(p.name for p in (SCRIPT_DIR / "docs" / "sponsorships").glob("*.md")) if (SCRIPT_DIR / "docs" / "sponsorships").is_dir() else []
    diag["policies"] = policies
    diag["sponsorships"] = sponsorships

    if shutil.which("gh"):
        try:
            iss = subprocess.run(
                ["gh", "issue", "list", "--repo", "open-neuromorphic/communications", "--state", "open", "--limit", "25", "--json", "number,title,assignees"],
                cwd=SCRIPT_DIR, capture_output=True, text=True, timeout=8, check=False,
            )
            if iss.returncode == 0 and iss.stdout.strip():
                diag["open_issues"] = json.loads(iss.stdout)
            prs = subprocess.run(
                ["gh", "pr", "list", "--repo", "open-neuromorphic/communications", "--state", "open", "--limit", "15", "--json", "number,title,headRefName"],
                cwd=SCRIPT_DIR, capture_output=True, text=True, timeout=8, check=False,
            )
            if prs.returncode == 0 and prs.stdout.strip():
                diag["open_prs"] = json.loads(prs.stdout)
        except Exception:
            pass
    return diag


def build_diagnostics_section(diag: dict) -> str:
    lines = [
        "## GOVERNANCE & GITHUB DIAGNOSTICS",
        "",
        f"- **Git:** `{diag.get('branch')}@{diag.get('commit')}` ({diag.get('dirty_count', 0)} dirty)",
        f"- **Policies (`docs/policies/`):** {', '.join(diag.get('policies') or []) or '(none)'}",
        f"- **Sponsorships/MOUs (`docs/sponsorships/`):** {', '.join(diag.get('sponsorships') or []) or '(none)'}",
    ]
    open_prs = diag.get("open_prs")
    if open_prs is not None:
        lines.append(f"- **Open PRs ({len(open_prs)}):**")
        for pr in open_prs:
            lines.append(f"  - `#{pr.get('number')}` {pr.get('title')} (`{pr.get('headRefName')}`)")
    open_issues = diag.get("open_issues")
    if open_issues is not None:
        lines.append(f"- **Open Issues ({len(open_issues)}):**")
        for issue in open_issues:
            assignees = [a.get("login") for a in (issue.get("assignees") or []) if a.get("login")]
            who = f" (@{', @'.join(assignees)})" if assignees else " (unassigned)"
            lines.append(f"  - `#{issue.get('number')}` {issue.get('title')}{who}")
    return "\n".join(lines) + "\n"


def build_git_history_section() -> str:
    lines = [
        "## RECENT ACTIVITY LOG (Git History)",
        "> *Last 10 non-merge commits for context.*",
        "",
    ]
    try:
        fmt = "--pretty=format:---COMMIT---%n%cd | [%h] %s"
        result = subprocess.run(
            ["git", "log", "--no-merges", "-n", "10", "--name-status", fmt, "--date=format:%Y-%m-%d %H:%M"],
            capture_output=True,
            text=True,
            cwd=SCRIPT_DIR,
            check=True,
        )
        if not result.stdout.strip():
            lines.append("*No git history found.*")
        else:
            for commit in result.stdout.strip().split("---COMMIT---"):
                commit = commit.strip()
                if not commit:
                    continue
                parts = commit.split("\n")
                lines.append(f"**{parts[0]}**")
                files_modified = [
                    f"  - `{line.strip()}`"
                    for line in parts[1:]
                    if re.match(r"^[A-Z]\d*\s+(.+)", line.strip())
                ]
                if files_modified:
                    lines.extend(files_modified)
                lines.append("")
    except Exception as e:
        lines.append(f"*(Could not read git history: {e})*")
    return "\n".join(lines)


def gather_repo_data(
    root_dir: Path,
    scopes: list[str],
    since: str | None = None,
    output_filename: str = "repository_report.md",
) -> tuple[str, str, int, dict[str, dict[str, int]]]:
    changed_files = get_changed_files_since(since) if since else None
    excluded_files = EXCLUDE_FILES | {os.path.basename(output_filename)}
    unignored_files = get_unignored_files(root_dir)

    map_paths: list[str] = []
    bundled_blocks: list[str] = []
    bundled_count = 0
    by_top_dir: dict[str, dict[str, int]] = defaultdict(lambda: {"files": 0, "bytes": 0})

    for root, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in sorted(dirs) if d not in EXCLUDE_DIRS]

        for f in sorted(files):
            if f in excluded_files or BUNDLE_FILE_RE.match(f) or f.startswith(".env."):
                continue

            ext = os.path.splitext(f)[1].lower().strip()
            if ext in EXCLUDE_EXTENSIONS:
                continue

            full_path = os.path.join(root, f)
            rel_path = os.path.relpath(full_path, root_dir).replace("\\", "/")
            if unignored_files is not None and rel_path not in unignored_files:
                continue
            map_paths.append(rel_path)

            if ext not in INCLUDE_EXTENSIONS:
                continue
            if changed_files is not None and rel_path not in changed_files:
                continue
            if not is_in_scope(rel_path, scopes):
                continue

            try:
                with open(full_path, "r", encoding="utf-8", errors="replace") as fh:
                    content = fh.read().strip()
                if not content:
                    continue

                lang = get_language(ext)
                fence = make_fence(content)
                bundled_blocks.extend([f"### `{rel_path}`", f"{fence}{lang}", content, fence, ""])
                bundled_count += 1
                top_dir = rel_path.split("/", 1)[0] if "/" in rel_path else "(root)"
                by_top_dir[top_dir]["files"] += 1
                by_top_dir[top_dir]["bytes"] += len(content.encode("utf-8"))
            except Exception as e:
                bundled_blocks.extend([f"### `{rel_path}`", f"> *Error reading file: {e}*", ""])

    map_paths.sort()
    map_str = "## DIRECTORY MAP\n```text\n" + "\n".join(map_paths) + "\n```\n"

    bundle_str = "## REPOSITORY SOURCE FILES\n\n"
    if bundled_count == 0:
        bundle_str += "> *No files matched the current scope and filter parameters.*\n"
    else:
        bundle_str += "\n".join(bundled_blocks)

    return map_str, bundle_str, bundled_count, dict(by_top_dir)


def main() -> None:
    t0 = time.monotonic()
    parser = argparse.ArgumentParser(
        formatter_class=argparse.RawDescriptionHelpFormatter,
        description="Generate an AI context bundle for the Open Neuromorphic communications repository.",
        epilog=(
            "EXAMPLES:\n"
            "  python3 gen.py                            # full repo (code mode)\n"
            "  python3 gen.py --spec                     # Antigravity governance handoff spec\n"
            "  python3 gen.py --scope governance --spec  # Charter, policies & MOUs spec\n"
            "  python3 gen.py --since dirty              # uncommitted/untracked changes\n"
        ),
    )
    parser.add_argument(
        "--scope",
        nargs="+",
        choices=["all", "governance", "initiatives", "github"],
        default=["all"],
        help="Repository sections to include (default: all).",
    )
    parser.add_argument("--since", help="Only bundle files changed since a commit SHA, 'yesterday', or 'dirty'.")
    parser.add_argument("--spec", action="store_true", help="Emit an Antigravity Handoff Spec directive.")
    parser.add_argument("--mode", choices=["code", "spec"], default=None, help="Alias for --spec ('code' or 'spec').")
    parser.add_argument("--git-history", action=argparse.BooleanOptionalAction, default=True, help="Include last 10 non-merge commits (default: on).")
    parser.add_argument("--with-git-history", action="store_true", dest="legacy_git_history", help=argparse.SUPPRESS)
    parser.add_argument("--diagnostics", action=argparse.BooleanOptionalAction, default=True, help="Include policy inventory & open GitHub issues/PRs (default: on).")
    parser.add_argument("--clipboard", action=argparse.BooleanOptionalAction, default=True, help="Copy output file URI to Linux clipboard (default: on).")
    parser.add_argument("--no-prompt", action="store_true", help="Emit only the raw repository archive without output rules.")
    parser.add_argument("-o", "--output", "--out", dest="output", default=None, help="Override output file path.")
    args = parser.parse_args()

    effective_mode = "spec" if (args.spec or args.mode == "spec") else "code"
    with_history = True if args.legacy_git_history else bool(args.git_history)
    scope_slug = "_".join(args.scope)

    if args.output:
        output_path = Path(args.output) if os.path.isabs(args.output) else SCRIPT_DIR / args.output
    else:
        output_path = TMP_DIR / f"onm_communications_{scope_slug}_{effective_mode}_bundle.md"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    terminology_note = (
        "CHARTER TERMINOLOGY: Always use **Core Leadership Team**, **Core Leadership Election**, "
        "and **Voting Members** (never legacy 'EC' / 'Executive Committee' or ambiguous bare 'members')."
    )

    if effective_mode == "spec":
        ai_directive = f"""# SYSTEM PROMPT & CONTEXT (AGENT HANDOFF / SPEC MODE)

REPO: `open-neuromorphic/communications` - governance (`docs/ONM-Organisational-Charter.md`), policies (`docs/policies/`), initiatives (`docs/initiatives/`), hosted projects/sponsorships, and `.github/` templates & workflows.
{terminology_note}

RULES (AGENT HANDOFF / SPEC MODE):
1. Purpose: Full-repo governance, policy, or workflow analysis before handing off edits or GitHub issue updates to Antigravity.
2. Do NOT emit full-file rewrites, bash heredoc scripts, or commit messages unless explicitly asked. Instead provide:
   - Policy/charter alignment check (flag any conflicts with ratified policies or historical/signed records).
   - File-by-file change specification and exact sections to update.
   - Cross-plane impact checklist (website copy, `discord-bot` enforcement, or GitHub issue updates).
"""
    else:
        ai_directive = f"""# SYSTEM PROMPT & CONTEXT

REPO: `open-neuromorphic/communications` - governance (`docs/ONM-Organisational-Charter.md`), policies (`docs/policies/`), initiatives (`docs/initiatives/`), hosted projects/sponsorships, and `.github/` templates & workflows.
{terminology_note}

RULES:
1. Deliver edits cleanly for CLI inspection via `git diff`:
   - Targeted edits: one compact `python3 - <<'__PATCH_EOF__'` block asserting `count == 1` per anchor before writing any file.
   - New files, small files (<80 lines), or heavy rewrites: self-contained bash script with `mkdir -p` and single-quoted heredocs (`<<'__ONM_FILE_EOF__'`).
   - Bulk/cross-cutting sweeps: Python 3 stdlib script (dry-run by default; `--apply` to write), flagging signed/historical records before mutating them.
2. Always include verification commands (`git status`, `git diff`, grep checks) and end with a commit message stating WHY and GOAL.
"""

    diagnostics = collect_diagnostics() if args.diagnostics else None
    git_history_str = build_git_history_section() + "\n" if with_history else ""
    dir_map_str, bundle_str, bundled_count, by_top_dir = gather_repo_data(
        SCRIPT_DIR,
        args.scope,
        args.since,
        output_path.name,
    )

    sections = [dir_map_str]
    if diagnostics:
        sections.append(build_diagnostics_section(diagnostics))
    if git_history_str:
        sections.append(git_history_str)
    sections.append(bundle_str)
    if not args.no_prompt:
        sections.insert(0, ai_directive)

    output = "\n".join(sections)
    output_path.write_text(output, encoding="utf-8")

    ms = int((time.monotonic() - t0) * 1000)
    size_kb = len(output.encode("utf-8")) / 1024
    est_tokens = len(output) // 4
    clip_res = copy_file_to_clipboard(output_path) if args.clipboard else None

    color = sys.stdout.isatty() and not os.environ.get("NO_COLOR")
    bold = lambda s: _style(s, "1", color)
    dim = lambda s: _style(s, "2", color)
    cyan = lambda s: _style(s, "36", color)
    green = lambda s: _style(s, "32", color)
    yellow = lambda s: _style(s, "33", color)

    ref = f"{(diagnostics or {}).get('branch') or '?'}@{(diagnostics or {}).get('commit') or '?'}"
    try:
        disp = output_path.relative_to(SCRIPT_DIR).as_posix()
    except ValueError:
        disp = str(output_path)

    print(f"\n{bold('ONM Communications Context Bundle')}  [{cyan(scope_slug)} / {effective_mode.upper()}]  {dim(ref)}")
    print(f"  {dim('Output ')}  {disp}")
    print(f"  {dim('Stats  ')}  {bold(f'{size_kb:.1f} KB')}  |  ~{est_tokens:,} tokens  |  {bundled_count} files  |  {ms:,} ms")
    if diagnostics:
        checks = [
            f"policies={len(diagnostics.get('policies') or [])}",
            f"sponsorships={len(diagnostics.get('sponsorships') or [])}",
        ]
        if "open_issues" in diagnostics:
            checks.append(f"open_issues={len(diagnostics['open_issues'])}")
        if "open_prs" in diagnostics:
            checks.append(f"open_prs={len(diagnostics['open_prs'])}")
        print(f"  {dim('Checks ')}  " + "  |  ".join(checks))
    if clip_res is not None:
        copied, detail = clip_res
        status = green(f"Copied file via {detail} (paste directly to attach)") if copied else yellow(f"Skipped ({detail})")
        print(f"  {dim('Clip   ')}  {status}")
    print()


if __name__ == "__main__":
    main()
