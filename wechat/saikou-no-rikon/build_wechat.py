# -*- coding: utf-8 -*-
import re, os, html

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)

PARA_RE = re.compile(
    r'<div class="para" id="p(\d+)">.*?data-start="([\d.]+)" data-end="([\d.]+)".*?'
    r'<p class="jp" lang="ja">(.+?)</p>\s*<p class="cn" lang="zh-CN">(.+?)</p>',
    re.S)
RUBY_RE = re.compile(r"<ruby>(.+?)<rt>(.+?)</rt></ruby>")

def load(path):
    src = open(path, encoding="utf-8").read()
    items = []
    for m in PARA_RE.finditer(src):
        idx, st, en, jp, cn = m.groups()
        items.append(dict(idx=int(idx), start=float(st), end=float(en), jp=jp.strip(), cn=cn.strip()))
    assert items, path
    for it in items:
        assert "<ruby>" not in re.sub(RUBY_RE, "", it["jp"]), "unexpected tag"
    return items

def ts(sec):
    return "%d:%02d" % (int(sec) // 60, int(sec) % 60)

def restyle(jp):
    jp = re.sub(r"<span[^>]*>(.*?)</span>", r"\1", jp)
    return RUBY_RE.sub(
        lambda m: '<ruby>%s<rt style="font-size:0.55em;color:#a09a90;font-weight:400;letter-spacing:0;">%s</rt></ruby>'
        % (m.group(1), m.group(2)), jp)

def to_md(jp):
    jp = re.sub(r"<span[^>]*>(.*?)</span>", r"\1", jp)
    return RUBY_RE.sub(lambda m: "[%s]{%s}" % (m.group(1), m.group(2)), jp)

A = load(os.path.join(ROOT, "saikou-no-rikon", "index.html"))      # 光生 -> 结夏（SP）
B = load(os.path.join(ROOT, "saikou-no-rikon-2", "index.html"))    # 结夏 -> 光生（第8话）

def blocks(items, dated=False):
    out = []
    for it in items:
        out.append('<section style="margin:0 0 30px 0;">')
        if dated and it["idx"] == 12:
            out.append('<p style="margin:0 0 6px 0;font-size:13px;color:#8d8578;font-family:\'Hiragino Mincho ProN\',serif;">2014年2月8日</p>')
        out.append('<p style="margin:0 0 8px 0;font-size:11px;letter-spacing:0.12em;color:#b3aca2;'
                   'font-family:\'SF Mono\',Menlo,\'PingFang SC\',monospace;">'
                   '段落 %02d ｜ 原声 %s–%s</p>' % (it["idx"], ts(it["start"]), ts(it["end"])))
        out.append('<p style="margin:0 0 8px 0;font-size:16.5px;line-height:2.0;color:#232019;'
                   'font-family:\'Hiragino Mincho ProN\',\'Yu Mincho\',\'Songti SC\',serif;">%s</p>' % restyle(it["jp"]))
        out.append('<p style="margin:0;font-size:13px;line-height:1.8;color:#8d8578;'
                   'font-family:\'PingFang SC\',\'Hiragino Sans GB\',sans-serif;">%s</p>' % it["cn"])
        out.append('</section>')
    return "\n".join(out)

def audio_note(path, span, exists):
    return ('<section style="margin:28px 0 34px 0;padding:14px 16px;background:#f7f3ea;'
            'border-left:3px solid #c9b899;border-radius:4px;">'
            '<p style="margin:0;font-size:12.5px;color:#8a7f6c;line-height:1.8;'
            'font-family:\'PingFang SC\',sans-serif;">'
            '【发布前替换】整段原声：%s（%s）<br/>在本行插入公众号「音频」，上传后用音频卡片替换本行并删除提示。'
            '段落时间码见各段上方小字，读者可对照播放进度。</p></section>' % (path, span))

body_parts = []
body_parts.append('<section id="article" style="max-width:640px;margin:0 auto;padding:8px 20px 44px;background:#ffffff;">')
body_parts.append('<p style="margin:0 0 6px 0;font-size:12px;letter-spacing:0.3em;color:#b5aa96;text-align:center;'
                  'font-family:\'PingFang SC\',sans-serif;">最高の離婚</p>')
body_parts.append('<h1 style="margin:0 0 12px 0;font-size:23px;line-height:1.5;color:#1e1b16;text-align:center;font-weight:600;">两封没有寄出的信</h1>')
body_parts.append('<p style="margin:0 0 36px 0;font-size:13px;color:#9b958a;text-align:center;line-height:1.7;">'
                  '致光生 ／ 致结夏　原文·假名注音·中译</p>')

body_parts.append('<section style="margin:0 0 18px 0;"><p style="margin:0;font-size:14px;line-height:1.95;color:#58524a;">'
                  '《最高的离婚》里有两封没有寄出的信：一封是结夏搬出那个家之后写给光生的，一封是两年后光生写给结夏的。'
                  '两封都没到对方手里，却把一段婚姻里的笨拙、别扭和不甘，说得干干净净。</p></section>')
body_parts.append('<section style="margin:0 0 36px 0;"><p style="margin:0;font-size:13px;line-height:1.9;color:#8d8578;">'
                  '日文原文逐字保留，汉字上方为假名读音（只标容易拿不准的字），灰字为中文译文；段首小字是对应原声的时间码。</p></section>')

# —— 结夏 → 光生（第 8 话）
body_parts.append('<p style="margin:44px 0 6px 0;font-size:15px;color:#1e1b16;font-weight:600;letter-spacing:0.16em;">第一封</p>')
body_parts.append('<p style="margin:0 0 6px 0;font-size:18px;color:#1e1b16;line-height:1.6;font-family:\'Hiragino Mincho ProN\',serif;">光生さんへ</p>')
body_parts.append('<p style="margin:0 0 20px 0;font-size:12px;color:#a49c8f;">結夏より　第8話　封されなかった手紙</p>')
body_parts.append(audio_note("../../assets/audio/saikou-no-rikon-2-ep8-letter.m4a", "00:06–04:33，長さ 4:28", True))
body_parts.append(blocks(B))

body_parts.append('<section style="margin:46px 0 0 0;border-top:1px solid #eee;"></section>')
# —— 光生 → 结夏（SP）
body_parts.append('<p style="margin:40px 0 6px 0;font-size:15px;color:#1e1b16;font-weight:600;letter-spacing:0.16em;">第二封</p>')
body_parts.append('<p style="margin:0 0 6px 0;font-size:18px;color:#1e1b16;line-height:1.6;font-family:\'Hiragino Mincho ProN\',serif;">星野結夏さま</p>')
body_parts.append('<p style="margin:0 0 20px 0;font-size:12px;color:#a49c8f;">浜崎光生　2014 特別篇　目黒川沿いにて</p>')
body_parts.append(audio_note("../../assets/audio/saikou-no-rikon-sp-letter.m4a", "06:06–12:56，長さ 6:50", True))
body_parts.append(blocks(A, dated=True))
body_parts.append('<p style="margin:14px 0 0 0;text-align:right;font-size:15px;color:#5d564b;'
                  'font-family:\'Hiragino Mincho ProN\',\'Songti SC\',serif;letter-spacing:0.08em;">浜崎 光生</p>')

body_parts.append('<section style="margin:46px 0 0 0;padding-top:22px;border-top:1px solid #eee;">'
                  '<p style="margin:0;font-size:12px;line-height:1.85;color:#b0a99e;">'
                  '原文出自『最高の離婚』（フジテレビ，2013；2014 特別篇），脚本：坂元裕二。'
                  '中文译文为本项目自译，仅供学习研究，版权归原作者及富士电视台所有。</p></section>')
body_parts.append('</section>')

HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>两封没有寄出的信 · 公众号排版稿</title>
<style>
  body { margin:0; padding:0 0 90px; background:#f2f0eb; }
  .toolbar { position:fixed; top:0; left:0; right:0; z-index:99; display:flex; gap:10px; align-items:center;
             padding:10px 16px; background:rgba(255,255,255,.95); border-bottom:1px solid #e5e2da;
             font-family:'PingFang SC',sans-serif; font-size:13px; color:#6a6459; }
  .toolbar button { padding:8px 16px; border:none; border-radius:16px; background:#8c2f24; color:#fff; font-size:13px; cursor:pointer; }
  .toolbar button.ghost { background:#fff; color:#8c2f24; border:1px solid #8c2f24; }
  .wrap { margin:64px auto 0; background:#fff; box-shadow:0 2px 20px rgba(0,0,0,.05); max-width:680px; }
</style>
</head>
<body>
<div class="toolbar">
  <button onclick="copyRich()">复制全文（带注音）</button>
  <button class="ghost" onclick="selectAll()">手动全选</button>
  <span>复制后到公众号后台正文粘贴</span>
</div>
<div class="wrap">
""" + "\n".join(body_parts) + """
</div>
<script>
function selectAll(){
  var r = document.createRange();
  r.selectNodeContents(document.getElementById('article'));
  var s = window.getSelection(); s.removeAllRanges(); s.addRange(r);
}
function copyRich(){
  selectAll();
  var node = document.getElementById('article');
  var html = node.outerHTML, text = node.innerText;
  function fallback(){
    var ok = document.execCommand('copy');
    alert(ok ? '已复制。去公众号后台粘贴即可。' : '浏览器拦住了自动复制，请手动全选复制。');
  }
  if (navigator.clipboard && window.ClipboardItem){
    navigator.clipboard.write([new ClipboardItem({
      'text/html': new Blob([html], {type:'text/html'}),
      'text/plain': new Blob([text], {type:'text/plain'})
    })]) .then(function(){ alert('已复制。去公众号后台粘贴即可。'); })
      .catch(fallback);
  } else { fallback(); }
}
</script>
</body>
</html>
"""

md = ["# 两封没有寄出的信", "", "*致光生 ／ 致结夏　原文·假名注音·中译*", "",
      "> 注音语法：`[汉字]{假名}`。整篇粘进 doocs 微信 Markdown 编辑器（md.5km.tech）或阮一峰 wechat-format，即可渲染成 ruby 注音后同步到公众号草稿箱。", "",
      "## 第一封　光生さんへ（第 8 話）", "",
      "【整段原声：../../assets/audio/saikou-no-rikon-2-ep8-letter.m4a（00:06–04:33，4:28）——发布前在此插入音频】", ""]
for it in B:
    md += ["段落 %02d ｜ 原声 %s–%s" % (it["idx"], ts(it["start"]), ts(it["end"])), "",
           to_md(it["jp"]), "", "> " + it["cn"], ""]
md += ["## 第二封　星野結夏さま（2014 特別篇）", "",
       "【整段原声：../../assets/audio/saikou-no-rikon-sp-letter.m4a（06:06–12:56，6:50）——发布前在此插入音频】", ""]
for it in A:
    md += ["段落 %02d ｜ 原声 %s–%s" % (it["idx"], ts(it["start"]), ts(it["end"]), ), "",
           to_md(it["jp"]), "", "> " + it["cn"], ""]
md += ["---", "", "原文出自『最高の離婚』（フジテレビ，2013；2014 特別篇），脚本：坂元裕二。中文译文为本项目自译，仅供学习研究。", ""]

open(os.path.join(OUT, "saikou-no-rikon-wechat.html"), "w", encoding="utf-8").write(HTML)
md_text = "\n".join(md)
md_text = md_text.replace("段落 12 ｜ 原声 6:36–6:50\n\n目黒川沿い", "段落 12 ｜ 原声 6:36–6:50\n\n2014年2月8日\n\n目黒川沿い")
md_text = md_text.replace("---\n\n原文出自", "浜崎 光生\n\n---\n\n原文出自")
open(os.path.join(OUT, "saikou-no-rikon-wechat.md"), "w", encoding="utf-8").write(md_text)
print("segments:", len(A), len(B), "ruby:", sum(len(RUBY_RE.findall(i["jp"])) for i in A + B))
