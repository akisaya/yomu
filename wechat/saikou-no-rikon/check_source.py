# -*- coding: utf-8 -*-
import os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

def load_index(p):
    s = open(p, encoding="utf-8").read()
    items = []
    for m in re.finditer(r'<p class="jp" lang="ja">(.+?)</p>\s*<p class="cn" lang="zh-CN">(.+?)</p>', s, re.S):
        jp = re.sub(r"<ruby>(.+?)<rt>.+?</rt></ruby>", r"\1", m.group(1))
        items.append((jp, m.group(2)))
    return items

def load_source(p):
    s = open(p, encoding="utf-8").read()
    secs = re.split(r"\n## 第 (\d+) 段\n", s)[1:]
    out = []
    for i in range(0, len(secs), 2):
        body = secs[i + 1]
        m = re.search(r"\*\*原文\*\*\n\n(.*?)\n\n\*\*中文\*\*", body, re.S)
        c = re.search(r"\*\*中文\*\*\n\n(.*?)(?:\n\n|$)", body, re.S)
        jp = "".join(x.lstrip("> ").rstrip() for x in m.group(1).strip().split("\n"))
        out.append((jp, c.group(1).lstrip("> ").strip()))
    return out

for slug in ["saikou-no-rikon", "saikou-no-rikon-2"]:
    a = load_index(os.path.join(ROOT, slug, "index.html"))
    b = load_source(os.path.join(ROOT, slug, "source.md"))
    print(f"== {slug}: index {len(a)} 段 / source {len(b)} 段")
    n = 0
    for i, ((j1, c1), (j2, c2)) in enumerate(zip(a, b), 1):
        if j1 != j2:
            n += 1
            print(f"  [日文差异 p{i}]\n   index : {j1}\n   source: {j2}")
        if c1 != c2:
            n += 1
            print(f"  [译文差异 p{i}]\n   index : {c1}\n   source: {c2}")
    print(f"  差异条目：{n}")
