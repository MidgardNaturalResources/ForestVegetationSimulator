#!/usr/bin/env python3
"""Claude Code PreToolUse hook for the Bash tool.

Blocks, before the command runs: creating, renaming, copying or deleting branches,
adding worktrees, deleting remote refs, skipping git hooks, and creating or deleting
refs through the GitHub REST API. Exit code 2 blocks the call; stderr goes to Claude.
The git hooks in this directory are the backstop for what this text matching misses.
"""
import json
import os
import re
import shlex
import sys

SEPARATORS = {";", "&&", "||", "|", "&", "|&", "(", ")", ";;", "{", "}"}
WRAPPERS = {"sudo", "env", "command", "time", "nohup", "exec", "nice"}
SHELLS = {"bash", "sh", "zsh", "dash"}
BRANCH_LIST_FLAGS = {"--list", "--contains", "--no-contains", "--merged", "--no-merged", "--points-at"}
BRANCH_LONG_DANGER = ("--delete", "--move", "--copy", "--force", "--track", "--no-track",
                      "--set-upstream-to", "--unset-upstream", "--edit-description")
GIT_OPTIONS_WITH_VALUE = {"-C", "-c", "--git-dir", "--work-tree", "--namespace", "--super-prefix"}


def block(message):
    sys.stderr.write("Blocked by githooks/guard-bash.py: " + message + "\n")
    sys.stderr.write("The only approved branch is the one in githooks/allowed-branch. "
                     "Do not create, switch to, push to, rename or delete other branches.\n")
    sys.exit(2)


def strip_heredocs(command):
    out, lines, i = [], command.split("\n"), 0
    while i < len(lines):
        line = lines[i]
        out.append(line)
        i += 1
        m = re.search(r"<<-?\s*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\1", line)
        if m:
            word = m.group(2)
            while i < len(lines) and lines[i].strip() != word:
                i += 1
            i += 1
    return "\n".join(out)


def newlines_to_semicolons(text):
    out, quote, escaped = [], None, False
    for ch in text:
        if escaped:
            out.append(ch)
            escaped = False
        elif ch == "\\" and quote != "'":
            out.append(ch)
            escaped = True
        elif quote:
            if ch == quote:
                quote = None
            out.append(ch)
        elif ch in "'\"":
            quote = ch
            out.append(ch)
        elif ch == "\n":
            out.append(" ; ")
        else:
            out.append(ch)
    return "".join(out)


def tokenize(text):
    lex = shlex.shlex(text, posix=True, punctuation_chars=True)
    lex.whitespace_split = True
    lex.commenters = ""
    return list(lex)


def segments(command):
    text = newlines_to_semicolons(strip_heredocs(command))
    try:
        toks = tokenize(text)
    except ValueError:
        toks = []
        for part in re.split(r"[\n;]", text):
            try:
                toks.extend(tokenize(part))
            except ValueError:
                toks.extend(part.split())
            toks.append(";")
    seg = []
    for t in toks:
        if t in SEPARATORS:
            if seg:
                yield seg
            seg = []
        else:
            seg.append(t)
    if seg:
        yield seg


def git_sub(args):
    i = 0
    while i < len(args):
        a = args[i]
        if a in GIT_OPTIONS_WITH_VALUE:
            i += 2
        elif a.startswith("-"):
            i += 1
        else:
            return a, args[i + 1:]
    return None, []


def check_branch(rest):
    listing = any(a in BRANCH_LIST_FLAGS or a.startswith(("--contains=", "--merged=", "--no-merged=",
                                                          "--points-at=")) or a == "-l" for a in rest)
    positional = []
    for a in rest:
        if a == "--":
            continue
        if a.startswith("--"):
            if a.startswith(BRANCH_LONG_DANGER):
                block("git branch %s changes branches." % a)
        elif a.startswith("-") and len(a) > 1:
            if re.search(r"[dDmMcCfutT]", a[1:]):
                block("git branch %s changes branches." % a)
        else:
            positional.append(a)
    if positional and not listing:
        block("git branch %s creates a branch." % " ".join(positional))


def check_git(args):
    sub, rest = git_sub(args)
    if "--no-verify" in args:
        block("--no-verify skips the git hooks.")
    if sub == "commit" and any(re.fullmatch(r"-[A-Za-z]*n[A-Za-z]*", a) for a in rest):
        block("git commit -n skips the git hooks.")
    if sub == "branch":
        check_branch(rest)
    elif sub == "checkout":
        for a in rest:
            if a == "--":
                break
            if a in ("--orphan", "-t", "--track") or re.match(r"^-[bB]", a):
                block("git checkout %s creates a branch." % a)
    elif sub == "switch":
        for a in rest:
            if a == "--":
                break
            if a in ("--create", "--force-create", "--orphan") or re.match(r"^-[cC]", a):
                block("git switch %s creates a branch." % a)
    elif sub == "worktree":
        if rest and rest[0] == "add":
            block("git worktree add creates a worktree and usually a branch.")
    elif sub == "push":
        for a in rest:
            if a in ("--delete", "-d") or re.match(r"^\+?:.", a):
                block("git push %s deletes a remote ref." % a)


def check_segment(seg, depth=0):
    i = 0
    while i < len(seg):
        t = seg[i].lstrip("`")
        if re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", t) or t in ("!", "then", "do", "else"):
            i += 1
        elif t in WRAPPERS:
            i += 1
            while i < len(seg) and seg[i].startswith("-"):
                i += 1
        else:
            break
    if i >= len(seg):
        return
    cmd = os.path.basename(seg[i].lstrip("`"))
    args = seg[i + 1:]
    if cmd in SHELLS and depth < 3:
        for j, a in enumerate(args):
            if re.fullmatch(r"-[A-Za-z]*c", a) and j + 1 < len(args):
                check_command(args[j + 1], depth + 1)
    elif cmd == "git":
        check_git(args)
    elif cmd in ("gh", "curl", "wget", "http", "https"):
        for a in args:
            if "git/refs" in a or "createRef" in a or "deleteRef" in a:
                block("%s call on git refs creates or deletes branches." % cmd)


def check_command(command, depth=0):
    for seg in segments(command):
        check_segment(seg, depth)


def main():
    try:
        data = json.load(sys.stdin)
    except ValueError:
        sys.exit(0)
    if data.get("tool_name") != "Bash":
        sys.exit(0)
    command = (data.get("tool_input") or {}).get("command") or ""
    check_command(command)
    sys.exit(0)


if __name__ == "__main__":
    main()
