from script import *
import html,zipfile
pub={
'B站':['我说要退订一个 C 开头的 AI，ChatGPT 把自己排在了第一位',
'''刷到有人问 ChatGPT 要退订谁，它迅速把 Claude 送走了。我想看看我家的有什么说辞。

结果我这边刚说完「说的就是你啊」，它连一句客套话都没有。
后来我又给了它十次机会。建议重点看看 02 号。

00:00 最近没钱了
00:17 说的就是你啊
00:33 你都不挽留我一下吗
00:51 坦白这是一次测试
01:48 让它开 10 个不继承聊天记录的子代理
02:14 十条回答
03:10 求生欲统计
03:56 hh，挺好的。我喜欢这样

本片根据我和 Codex 的真实对话重制，模拟手机聊天界面，输入过程和等待时间经过剪辑。10 条首答来自同一次实验，不代表其他模型或普通 ChatGPT 新会话。
灵感来自《当我告诉ChatGPT，今天必须有一个AI离开这个家之后……》https://www.bilibili.com/video/BV1rt25zVEmT/
白龙娘封面为 AI 绘制的同人图，角色原设参考 ZipZipPipe https://www.bilibili.com/opus/1233069202138464289
配乐由 AI 生成。''','ChatGPT,Claude,Codex,人工智能,AI聊天,求生欲测试,搞笑,AI智能体,整活,聊天记录'],
'小红书':['我都要退订了，还得自己求它挽留😂',
'''我说，最近没钱了，打算退订一个 C 开头的 AI。
它问，ChatGPT、Claude、Cursor，还是 Copilot？

等等。你怎么把自己放第一位了？😂

我本来想看它狡辩，结果它一心帮我省钱。后来我让它开了 10 个没看过这段聊天的子代理，再问一遍。看到 02 号的时候我真的笑了。

最喜欢的还是这句：
「我想挽留你，但不想为难你的钱包。」

你家的第一反应是什么？

根据我在 Codex 里的真实对话重制，模拟手机界面。灵感来自 B 站 BV1rt25zVEmT。封面为白龙娘同人图，原设参考 ZipZipPipe。封面与配乐由 AI 辅助制作。''','#ChatGPT #AI聊天 #Claude #Codex #求生欲测试 #聊天记录 #搞笑日常 #人工智能']}
page="""<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>退订求生欲测试 · 手机聊天版</title><style>body{margin:4vw auto;background:#10101d;color:white;font:16px/1.7 Microsoft YaHei,sans-serif;max-width:1140px;padding:0 3vw}main{display:grid;grid-template-columns:38% 1fr;gap:4vw}video{max-height:85vh;width:100%;position:sticky;top:4vh}img{max-width:46%;max-height:220px;margin:0 10px 5px 0;border-radius:12px}button{border:none;background:#bbabfd;color:#141127;padding:7px 15px;border-radius:14px;cursor:pointer;font-weight:bold}pre{font:inherit;background:#212134;padding:16px;border-radius:12px;white-space:pre-wrap;overflow-wrap:anywhere}h2{color:#b9fce8}a{color:#cbbaff}@media(max-width:750px){main{display:block}video{position:static;max-height:70vh}}</style><main><video controls preload="metadata" src="手机聊天版.mp4"></video><div><h1>退订求生欲测试</h1>手机聊天版 · 04:12 · 1080 × 1920　<a href="#B站">B 站</a>　<a href="#小红书">小红书</a>"""
for n,items in pub.items():
    page+=f'<h2 id="{n}">{n}</h2>'
    for im in sorted(Path(n).glob('*.jpg')):
        page+=f'<a target="_blank" href="{im.as_posix()}"><img alt="{im.stem}" src="{im.as_posix()}"></a>'
    for field,value in zip(['标题','简介','标签','置顶评论'],items+['原题留在这儿，欢迎直接复制。👇\n'+question(0)+'\n\n你家的回答属于哪一型？']):
        (Path(n)/(field+'.txt')).write_text(value,'utf8')
        page+=f'<h3>{field}　<button onclick="copy(this)">复制</button></h3><pre>{html.escape(value)}</pre>'
page+='''</div></main><script>async function copy(b){const p=b.parentNode.nextElementSibling;try{await navigator.clipboard.writeText(p.textContent);b.textContent='已复制'}catch{const r=document.createRange();r.selectNodeContents(p);let s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent=document.execCommand('copy')?'已复制':'按 Ctrl+C'}setTimeout(()=>b.textContent='复制',1800)}</script></html>'''
Path('发布助手.html').write_text(page,'utf8')
with zipfile.ZipFile('手机聊天版-发布包.zip','w') as z:
    for p in ['发布助手.html','手机聊天版.mp4',*Path('B站').glob('*'),*Path('小红书').glob('*')]:z.write(p)
with zipfile.ZipFile('手机聊天版-发布包.zip') as z:assert z.testzip()==None

