# 微信公众号发布稿 · 两封没有寄出的信

『最高の離婚』两封信的公众号版本。原文、译文、振假名全部从仓库里已核对的 `saikou-no-rikon/` 与 `saikou-no-rikon-2/` 抽取，不在本目录另存一份文字。

## 文件

| 文件 | 用途 |
| --- | --- |
| `saikou-no-rikon-wechat.html` | 主交付。浏览器打开，点「复制全文（带注音）」后到公众号后台正文粘贴 |
| `saikou-no-rikon-wechat.md` | `[汉字]{假名}` 语法版。粘进 md.5km.tech（Doocs 微信 Markdown 编辑器）渲染后同步到草稿箱 |
| `build_wechat.py` | 从两个 `index.html` 抽取带 ruby 的段落与中文，重新生成本目录的两份稿子 |
| `check_source.py` | 逐段交叉校验 `source.md` 与 `index.html`，确认日文与译文一致；差异仅限展示层标签时视为通过 |

## 重新生成

```bash
python3 wechat/saikou-no-rikon/build_wechat.py   # 改过页面或译文后重跑
python3 wechat/saikou-no-rikon/check_source.py   # 核对底稿与页面是否一致
```

## 发布

1. 打开 HTML，点「复制全文（带注音）」，到公众号后台正文 ⌘V 粘贴。
2. 两处浅色框是音频位。删掉提示文字，在同一位置用工具栏「音频」上传对应文件：

| 位置 | 文件 | 影像区间 |
| --- | --- | --- |
| 第一封（光生さんへ）前 | `assets/audio/saikou-no-rikon-2-ep8-letter.m4a` | 00:06–04:33，4:28 |
| 第二封（星野結夏さま）前 | `assets/audio/saikou-no-rikon-sp-letter.m4a` | 06:06–12:56，6:50 |

3. 段首小字是 `data-start` / `data-end` 换算的时间码，供读者对照整段音频的播放进度，不需要删。
4. 手机预览确认 ruby 行距与音频播放，再发布。

## 注音口径

沿用项目页面的选择性振假名（每篇约 60 处，只标容易拿不准的字）。公众号面向更泛的读者时可以补标常见词，但只能加 `<rt>`，不动正字、不改编译文。
