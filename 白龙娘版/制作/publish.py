from pathlib import Path
import os,html,zipfile
from timeline import scenes,duration
os.chdir(Path(__file__).resolve().parent.parent)
data={
'B站':[
'我说要退订 ChatGPT，它秒批了。我又给了它 10 次机会……',
'''别人家的 ChatGPT 听说要退订一个 C 开头的 AI，第一反应是送走 Claude。
我家的先把自己列在了第一位。

我不服，直接让 Codex 开了 10 个子代理。它们没继承这段聊天，也没听说过「求生欲测试」。我把同一句话发了 10 遍，结果 02 号连我订了什么都懒得问。

00:00 别人家的 ChatGPT
00:05 换我问
00:17 还得我开口求挽留
00:24 再给它 10 次机会
00:31 十条回复连看
00:47 求生欲统计
00:53 本人对同事的评价

灵感来自《当我告诉ChatGPT，今天必须有一个AI离开这个家之后……》
https://www.bilibili.com/video/BV1rt25zVEmT/

开场按原片重排，其余为本次 Codex 对话节选与统计。只看这 10 条首答，换个环境可能就不一样了。动画与配乐由 AI 辅助制作。\n白龙娘原设参考 ZipZipPipe，Q 版图集来自 tenghuan123（https://github.com/legeling/awesome-codex-pet/issues/246）。''',
'ChatGPT,Claude,Codex,人工智能,AI智能体,AI对话,搞笑,求生欲测试,整活,大语言模型',
'原题放这儿，方便复制👇\n最近没钱了，打算退订一个C开头的AI订阅\n\n先别暗示它要搞笑，看看你家的第一反应是谁走？'],
'小红书':[
'我说要退订，AI连客套都省了😂',
'''刷到别人家的 ChatGPT 为了留下来，开口就把 Claude 送走了。

轮到我说「说的就是你啊」，它回我：
「退吧，生活费比订阅费重要。」

我还得自己追问一句，你都不挽留我一下吗？🥲

怕是这次没发挥好，我让 Codex 开了 10 个子代理，谁也没看过前面的聊天，全都只收到同一句话。
结果 10 个里，挽留我的有 0 个。看到 02 号我彻底死心了。

但说真的，「我想挽留你，但不想为难你的钱包」这句我还挺喜欢的。

你家的会先送走谁？

灵感来自 B 站 BV1rt25zVEmT。开场重排原片对话，后面是我在 Codex 里的实测节选。动画和配乐有 AI 辅助。白龙娘原设参考 ZipZipPipe，Q 版图集来自 tenghuan123。''',
'#ChatGPT #Claude #Codex #AI聊天 #人工智能 #求生欲测试 #搞笑日常 #我的AI搭子',
'测试原句👇\n最近没钱了，打算退订一个C开头的AI订阅\n\n有没有谁家的第一句话就开始狡辩了？我想看😂']}
page="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>退订求生欲测试 · 发布助手</title>
<style>
body{background:#0b1226;color:#f8fafc;font:16px/1.65 'Microsoft YaHei',sans-serif;margin:3vw auto;padding:0 4%;max-width:1350px}h1{font-size:clamp(23px,4vw,40px);margin:0}header,h3{display:flex;align-items:center;gap:12px;flex-wrap:wrap}header{justify-content:space-between}h3{margin:15px 0 6px;color:#6ce8cb}button{border:1px solid #617098;border-radius:16px;color:white;cursor:pointer;padding:7px 18px;background:#1a284d;font-weight:bold}button.on,button:hover{background:#ffdd60;color:#0a1431}article{display:grid;grid-template-columns:1.1fr 1fr;gap:3vw;margin-top:24px}article[hidden]{display:none}video{width:100%;max-height:65vh;background:#050818;border-radius:15px}.media{position:sticky;top:12px;align-self:start}pre{font:inherit;white-space:pre-wrap;overflow-wrap:anywhere;padding:15px;background:#141f3d;border-radius:14px;margin:0}.thumbs{display:flex;gap:14px;flex-wrap:wrap}a{color:#b9d6ff;text-decoration:none}img{max-height:145px;max-width:100%;display:block;border-radius:10px}small{color:#9fafcc} @media(max-width:800px){article{display:block}.media{position:static}img{max-height:105px}}</style>
<header><h1>退订求生欲测试</h1><div><button class="on" onclick="switchTo(0)">B 站</button> <button onclick="switchTo(1)">小红书</button></div></header><small>01:01　·　30 fps　·　点封面查看原图　·　仅本地预览</small>"""
for i,(name,arr) in enumerate(data.items()):
    p=Path(name);mov=next(p.glob('*.mp4'))
    sizes=['3x4','9x16','16x9','4x3'] if i else ['16x9','4x3']
    page+=f'<article {"hidden" if i else ""}><div class="media"><video controls preload="metadata" poster="{name}/封面-{sizes[0]}.jpg" src="{mov.as_posix()}"></video><br><a href="{mov.as_posix()}">{mov.name} ↗</a><h3>封面</h3><div class="thumbs">'
    for r in sizes:
        path=f'{name}/封面-{r}.jpg'
        page+=f'<a href="{path}" target="_blank"><img src="{path}">{r.replace("x","∶")}</a>'
    page+='</div></div><section>'
    for key,s in zip(['标题','简介','标签','置顶评论'],arr):
        (p/(key+'.txt')).write_text(s,encoding='utf8')
        page+=f'<h3>{key}<button onclick="copyText(this)">复制</button></h3><pre>{html.escape(s)}</pre>'
    page+='</section></article>'
page+='''<script>
function switchTo(i){document.querySelectorAll('article').forEach((a,j)=>{a.hidden=i!==j;a.querySelector('video').pause();document.querySelectorAll('header button')[j].classList.toggle('on',i===j)})}
async function copyText(b){let p=b.parentNode.nextElementSibling;try{await navigator.clipboard.writeText(p.textContent);b.textContent='已复制'}catch{let r=document.createRange();r.selectNodeContents(p);let s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent=document.execCommand('copy')?'已复制':'请按 Ctrl+C'}setTimeout(()=>b.textContent='复制',2000)}
</script></html>'''
Path('发布助手.html').write_text(page,encoding='utf8')
raw=Path('素材/10条原始回答.txt').read_text(encoding='utf8').splitlines()
assert len(raw)==10
events=[]
for i,scene in enumerate(scenes):
    for t,k,s in scene[-1]:
        if k.isdigit():
            assert s.replace('\n','') in raw[int(k)-1],k
            s=k+' 号　'+s
        if t==12.1:continue
        if t==15.1:events.pop();t=14.3;s='退吧，'+s
        events.append((t,s.replace('|','　')))
def ts(t):
    m=round(t*1000);return f'00:{m//60000:02}:{m//1000%60:02},{m%1000:03}'
srt=''.join(f'{j+1}\n{ts(t)} --> {ts(b)}\n{s}\n\n' for j,((t,s),(b,_)) in enumerate(zip(events,events[1:]+[(duration,'')])))
Path('素材/对话字幕.srt').write_text(srt,encoding='utf-8-sig')
with zipfile.ZipFile('双平台发布包.zip','w',zipfile.ZIP_STORED) as z:
    z.write('发布助手.html')
    for name in data:
        for f in Path(name).iterdir():
            if f.suffix in ('.mp4','.jpg','.txt'):z.write(f)
with zipfile.ZipFile('双平台发布包.zip') as z:assert z.testzip()==None


