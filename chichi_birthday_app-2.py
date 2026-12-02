import streamlit as st
import streamlit.components.v1 as components
from datetime import datetime
from zoneinfo import ZoneInfo

st.set_page_config(page_title="For Mokshii ♡", page_icon="💖", layout="centered")

IST = ZoneInfo("Asia/Kolkata")
UNLOCK_TIME = datetime(2026, 12, 8, 0, 0, 0, tzinfo=IST)
TEST_MODE = False  # True = skip countdown for testing. Set back to False before sharing!

# ---------- GAME CODE (HTML/JS) ----------
CANDLES = r"""<style>body{margin:0;font-family:sans-serif;text-align:center}
#msg{color:#754d70;font-weight:700;font-size:18px;height:26px;margin:6px 0}
canvas{width:100%;max-width:360px;touch-action:none;border-radius:18px;background:#fff4fa;border:2px solid #d99fc1}
button{background:#e9b6d1;color:#653d60;border:1px solid #d99fc1;border-radius:16px;padding:8px 16px;font-weight:700;margin:4px}</style>
<div id="msg">Swipe your finger across the flames to blow them out 💨</div>
<canvas id="c" width="360" height="380"></canvas><br>
<button id="mic">🎤 Blow into your mic instead</button>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),msg=document.getElementById('msg');
const candles=[];
for(let i=0;i<7;i++){candles.push({x:62+i*39,y:130,lit:true,p:Math.random()*6});}
for(let i=0;i<7;i++){candles.push({x:62+i*39,y:215,lit:true,p:Math.random()*6});}
const cols=['#ff8fb8','#b69cff','#ffd37a','#8fe3d0'];
let smoke=[],conf=[],done=false;
function out(k){if(!k.lit)return;k.lit=false;for(let i=0;i<6;i++)smoke.push({x:k.x,y:k.y-30,vx:(Math.random()-.5)*.8,vy:-1-Math.random(),a:1});check();}
function check(){const n=candles.filter(k=>k.lit).length;
 if(n===0&&!done){done=true;msg.innerText='🎉 All 14 out! Make a wish, Chichi 🌟';
  for(let i=0;i<120;i++)conf.push({x:180,y:190,vx:(Math.random()-.5)*9,vy:-Math.random()*9-2,col:cols[i%4],a:1});}
 else if(!done)msg.innerText='Candles left: '+n+' 🕯️';}
function pos(e){const r=c.getBoundingClientRect();return{x:(e.clientX-r.left)*c.width/r.width,y:(e.clientY-r.top)*c.height/r.height};}
let down=false;
function blow(e){const p=pos(e);candles.forEach(k=>{if(Math.hypot(p.x-k.x,p.y-(k.y-30))<30)out(k);});}
c.addEventListener('pointerdown',e=>{down=true;blow(e)});
c.addEventListener('pointermove',e=>{if(down)blow(e)});
window.addEventListener('pointerup',()=>down=false);
document.getElementById('mic').onclick=async()=>{
 try{const s=await navigator.mediaDevices.getUserMedia({audio:true});
  const ac=new (window.AudioContext||window.webkitAudioContext)(),an=ac.createAnalyser(),src=ac.createMediaStreamSource(s);
  src.connect(an);const d=new Uint8Array(an.frequencyBinCount);msg.innerText='Blow now! 💨';
  (function loop(){an.getByteFrequencyData(d);const v=d.reduce((a,b)=>a+b,0)/d.length;
   if(v>35){const l=candles.filter(k=>k.lit);if(l.length)out(l[Math.floor(Math.random()*l.length)]);}
   if(!done)requestAnimationFrame(loop);})();
 }catch(err){msg.innerText='Mic not available - just swipe over the flames 💨';}};
function draw(t){x.clearRect(0,0,360,380);
 x.fillStyle='#f7c6dc';x.fillRect(30,245,300,110);x.fillStyle='#e9b6d1';x.fillRect(30,245,300,18);
 x.fillStyle='#d8c8ff';x.fillRect(50,160,260,85);x.fillStyle='#c4b0f5';x.fillRect(50,160,260,16);
 x.fillStyle='#fff';x.font='22px sans-serif';x.textAlign='center';x.fillText('Happy Birthday Chichi 💗',180,310);
 candles.forEach((k,i)=>{x.fillStyle=cols[i%4];x.fillRect(k.x-5,k.y-26,10,34);
  if(k.lit){const f=1+Math.sin(t/120+k.p)*.15;x.fillStyle='#ffb347';x.beginPath();x.ellipse(k.x,k.y-36,6*f,11*f,0,0,7);x.fill();
   x.fillStyle='#fff3a0';x.beginPath();x.ellipse(k.x,k.y-33,3,6*f,0,0,7);x.fill();}});
 smoke.forEach(s=>{s.x+=s.vx;s.y+=s.vy;s.a-=.015;x.fillStyle='rgba(150,150,150,'+Math.max(s.a,0)+')';x.beginPath();x.arc(s.x,s.y,4,0,7);x.fill();});
 smoke=smoke.filter(s=>s.a>0);
 conf.forEach(p=>{p.x+=p.vx;p.y+=p.vy;p.vy+=.25;p.a-=.006;x.globalAlpha=Math.max(p.a,0);x.fillStyle=p.col;x.fillRect(p.x,p.y,6,6);});
 x.globalAlpha=1;conf=conf.filter(p=>p.a>0);requestAnimationFrame(draw);}
requestAnimationFrame(draw);
</script>"""
BALLOONS = r"""<style>body{margin:0;font-family:sans-serif;text-align:center}
#msg{color:#754d70;font-weight:700;font-size:18px;height:28px;margin:6px 0}
canvas{width:100%;max-width:380px;touch-action:none;border-radius:18px;background:linear-gradient(#cfe9ff,#ffe5ef);border:2px solid #d99fc1}</style>
<div id="msg">Pop 15 balloons! 🎈 Tap them!</div>
<canvas id="c" width="380" height="440"></canvas>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),msg=document.getElementById('msg');
const cols=['#ff8fb8','#b69cff','#ffd37a','#8fe3d0','#ff9d76','#7fc4ff'];
const notes=["You're special 💗","Best friend ever 🎀","Chaotic queen 👑","So loved ✨","Main character 🌟","My person 💞","Pure sunshine ☀️","Stuck with me 😌","Iron Man would approve 🦸","Never change 💗"];
let b=[],parts=[],pops=0,GOAL=15,over=false;
function spawn(){b.push({x:30+Math.random()*320,y:470,r:26+Math.random()*10,v:.8+Math.random()*1.4,s:Math.random()*6,col:cols[Math.floor(Math.random()*6)]});}
for(let i=0;i<6;i++){spawn();b[i].y=200+Math.random()*250;}
function pop(k){b.splice(b.indexOf(k),1);pops++;
 for(let i=0;i<22;i++)parts.push({x:k.x,y:k.y,vx:(Math.random()-.5)*8,vy:(Math.random()-.5)*8,col:k.col,a:1});
 if(pops>=GOAL){over=true;msg.innerText='🎉 ALL POPPED! You are amazing, Chichi!';
  for(let i=0;i<150;i++)parts.push({x:190,y:220,vx:(Math.random()-.5)*12,vy:(Math.random()-.8)*12,col:cols[i%6],a:1.5});}
 else msg.innerText=notes[pops%notes.length]+'  ('+pops+'/'+GOAL+')';}
c.addEventListener('pointerdown',e=>{const r=c.getBoundingClientRect();
 const px=(e.clientX-r.left)*c.width/r.width,py=(e.clientY-r.top)*c.height/r.height;
 for(let i=b.length-1;i>=0;i--){if(Math.hypot(px-b[i].x,py-b[i].y)<b[i].r*1.3){pop(b[i]);break;}}});
function draw(t){x.clearRect(0,0,380,440);
 if(!over&&b.length<8&&Math.random()<.04)spawn();
 b.forEach(k=>{k.y-=k.v;k.x+=Math.sin(t/500+k.s)*.5;
  x.strokeStyle='#999';x.beginPath();x.moveTo(k.x,k.y+k.r*1.2);x.lineTo(k.x+Math.sin(t/300+k.s)*5,k.y+k.r*2.6);x.stroke();
  x.fillStyle=k.col;x.beginPath();x.ellipse(k.x,k.y,k.r,k.r*1.2,0,0,7);x.fill();
  x.fillStyle='rgba(255,255,255,.5)';x.beginPath();x.ellipse(k.x-k.r*.35,k.y-k.r*.4,k.r*.18,k.r*.3,0,0,7);x.fill();});
 b=b.filter(k=>k.y>-80);
 parts.forEach(p=>{p.x+=p.vx;p.y+=p.vy;p.vy+=.2;p.a-=.015;x.globalAlpha=Math.max(p.a,0);x.fillStyle=p.col;x.fillRect(p.x,p.y,6,6);});
 x.globalAlpha=1;parts=parts.filter(p=>p.a>0);requestAnimationFrame(draw);}
requestAnimationFrame(draw);
</script>"""
HEARTS = r"""<style>body{margin:0;font-family:sans-serif;text-align:center}
#msg{color:#754d70;font-weight:700;font-size:18px;height:28px;margin:6px 0}
canvas{width:100%;max-width:380px;touch-action:none;border-radius:18px;background:linear-gradient(#ffe5ef,#eee4ff);border:2px solid #d99fc1}
button{background:#e9b6d1;color:#653d60;border:1px solid #d99fc1;border-radius:16px;padding:8px 16px;font-weight:700;margin:6px}</style>
<div id="msg">Catch 15 hearts 💗 Avoid the broken ones 💔</div>
<canvas id="c" width="380" height="440"></canvas><br><button id="r">Play again ↻</button>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),msg=document.getElementById('msg');
let bx=190,items,score,over,tick;
function reset(){items=[];score=0;over=false;tick=0;msg.innerText='Catch 15 hearts 💗 Avoid the broken ones 💔';}
reset();document.getElementById('r').onclick=reset;
function mv(e){const r=c.getBoundingClientRect();bx=Math.min(350,Math.max(30,(e.clientX-r.left)*c.width/r.width));}
c.addEventListener('pointermove',mv);c.addEventListener('pointerdown',mv);
function draw(){x.clearRect(0,0,380,440);
 if(!over){tick++;if(tick%28===0)items.push({x:25+Math.random()*330,y:-20,v:2+Math.random()*2+score*.08,bad:Math.random()<.2});}
 x.font='30px sans-serif';x.textAlign='center';
 items.forEach(i=>{i.y+=i.v;x.fillText(i.bad?'💔':'💗',i.x,i.y);
  if(!over&&i.y>370&&i.y<420&&Math.abs(i.x-bx)<42){i.hit=true;
   if(i.bad){score=Math.max(0,score-2);msg.innerText='Ouch 💔 Score: '+score;}
   else{score++;msg.innerText='Score: '+score+' / 15 💗';}
   if(score>=15){over=true;msg.innerText='🎉 You caught them all! Love you Chichi 💗';}}});
 items=items.filter(i=>i.y<460&&!i.hit);
 x.fillText('🧺',bx,415);requestAnimationFrame(draw);}
draw();
</script>"""
MEMORY = r"""<style>body{margin:0;font-family:sans-serif;text-align:center}
#msg{color:#754d70;font-weight:700;font-size:18px;height:28px;margin:6px 0}
#g{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;max-width:340px;margin:auto}
.cd{height:72px;border-radius:14px;border:2px solid #d99fc1;background:linear-gradient(135deg,#e9b6d1,#c9b3ee);font-size:32px;cursor:pointer;color:#fff}
.cd.open{background:#fff4fa}
button.r{background:#e9b6d1;color:#653d60;border:1px solid #d99fc1;border-radius:16px;padding:8px 16px;font-weight:700;margin:10px}</style>
<div id="msg">Find all the matching pairs 💞</div><div id="g"></div><button class="r" id="r">Shuffle ↻</button>
<script>
const E=['💗','🎀','🎂','🎈','🍫','🌸','⭐','🦸'];
const g=document.getElementById('g'),msg=document.getElementById('msg');
let first=null,lock=false,moves=0,found=0;
function start(){g.innerHTML='';first=null;lock=false;moves=0;found=0;msg.innerText='Find all the matching pairs 💞';
 const d=[...E,...E].sort(()=>Math.random()-.5);
 d.forEach(e=>{const b=document.createElement('button');b.className='cd';b.innerText='?';
  b.onclick=()=>{if(lock||b.classList.contains('open'))return;b.classList.add('open');b.innerText=e;
   if(!first){first=b;return;}
   moves++;
   if(first.innerText===e){found++;first=null;msg.innerText=found===8?'🎉 Done in '+moves+' moves! You know us!':'Match! 💗';}
   else{lock=true;const a=first;first=null;setTimeout(()=>{a.classList.remove('open');a.innerText='?';b.classList.remove('open');b.innerText='?';lock=false;},700);}};
  g.appendChild(b);});}
document.getElementById('r').onclick=start;start();
</script>"""
SCRATCH = r"""<style>
body{font-family:sans-serif;margin:0}
.wrap{display:flex;flex-wrap:wrap;gap:14px;justify-content:center}
.card{position:relative;width:260px;height:110px;border-radius:16px;overflow:hidden;background:#fff4fa;border:2px solid #d99fc1}
.msg{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:700;color:#754d70;text-align:center;padding:6px}
canvas{position:absolute;top:0;left:0;touch-action:none}
</style>
<div class="wrap">__CARDS__</div>
<script>
document.querySelectorAll('canvas').forEach(cv=>{
 const ctx=cv.getContext('2d');const g=ctx.createLinearGradient(0,0,260,110);
 g.addColorStop(0,'#e9b6d1');g.addColorStop(1,'#c9b3ee');ctx.fillStyle=g;ctx.fillRect(0,0,260,110);
 ctx.fillStyle='#fff';ctx.font='700 18px sans-serif';ctx.textAlign='center';ctx.fillText('Scratch me ✨',130,62);
 let down=false;
 const sc=e=>{if(!down)return;const r=cv.getBoundingClientRect();
  ctx.globalCompositeOperation='destination-out';ctx.beginPath();ctx.arc(e.clientX-r.left,e.clientY-r.top,16,0,7);ctx.fill();};
 cv.addEventListener('pointerdown',e=>{down=true;sc(e)});
 cv.addEventListener('pointermove',sc);
 window.addEventListener('pointerup',()=>down=false);
});
</script>"""
COUNTDOWN = r"""<div style="font-family:sans-serif;text-align:center;color:#754d70;">
 <div id="t" style="font-size:34px;font-weight:700;margin-top:10px;"></div>
 <div style="margin-top:8px;font-size:16px;">days : hours : minutes : seconds</div></div>
<script>
const target=__TARGET__;
function tick(){const d=target-Date.now();
 if(d<=0){document.getElementById('t').innerText="It's time! 🎉";setTimeout(()=>window.parent.location.reload(),1500);return;}
 const p=n=>String(n).padStart(2,'0');
 document.getElementById('t').innerText=Math.floor(d/864e5)+" : "+p(Math.floor(d%864e5/36e5))+" : "+p(Math.floor(d%36e5/6e4))+" : "+p(Math.floor(d%6e4/1e3));}
tick();setInterval(tick,1000);
</script>"""

# ---------- DESIGN ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@400;500;600;700&display=swap');
html, body, [class*="css"] { font-family: 'Quicksand', sans-serif; }
.stApp { background: linear-gradient(135deg, #ffe5ef, #eee4ff); }
.main .block-container { max-width: 700px; padding-top: 3rem; }
h1, h2, h3, p, label { color: #754d70 !important; }
.stButton button {
    background: #e9b6d1; color: #653d60; border: 1px solid #d99fc1;
    border-radius: 18px; font-weight: 700; padding: 0.6rem 1.5rem;
}
.stButton button:hover { background: #dba4c5; color: white; }
</style>
""", unsafe_allow_html=True)

# ---------- SESSION STATE ----------
if "unlocked" not in st.session_state:
    st.session_state.unlocked = False
if "screen" not in st.session_state:
    st.session_state.screen = 0


def go(n):
    st.session_state.screen = n
    st.rerun()


# ---------- COUNTDOWN LOCK ----------
if datetime.now(IST) < UNLOCK_TIME and not TEST_MODE:
    st.markdown("<h1 style='text-align:center;'>Not yet, Mokshii 👀🔒</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align:center;'>Your surprise opens on 8 December 2026 at 12:00 AM 💗</h3>", unsafe_allow_html=True)
    components.html(COUNTDOWN.replace("__TARGET__", str(int(UNLOCK_TIME.timestamp() * 1000))), height=130)
    st.write("Come back when the clock hits zero 🎀")
    if st.button("Check again ↻"):
        st.rerun()
    st.stop()

# ---------- PASSWORD ----------
if not st.session_state.unlocked:
    st.markdown("<h1 style='text-align:center;'>A little surprise 💗</h1>", unsafe_allow_html=True)
    st.write("Before entering, prove you're the birthday princess.")
    st.caption("Hint: Your favourite Avenger character 🦸‍♂️")
    password = st.text_input("Enter the secret password", type="password")
    if st.button("Unlock ♡"):
        if password.strip().lower() == "ironman":
            st.session_state.unlocked = True
            st.rerun()
        else:
            st.error("Wrong password! Try again 😭")
    st.stop()

s = st.session_state.screen

# ---------- INTRO ----------
if s == 0:
    st.markdown("<h1 style='text-align:center;'>HAPPY 14TH, CHICHI!! 🎀</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align:center;'>For Mokshita ♡</h3>", unsafe_allow_html=True)
    st.write("Also known as Chichi.")
    st.write("8 years of friendship, countless memories and unlimited nonsense.")
    st.write("I made a tiny game for your very special day.")
    st.write("Ready, darling?")
    if st.button("LESSGOOO 💗"):
        go(1)

# ---------- QUIZ ----------
elif s == 1:
    st.title("Level 1 🎀")
    st.subheader("Our friendship in one sentence:")
    a = st.radio("Choose your answer:", ["A perfectly normal friendship", "A public safety concern", "A peaceful experience"], key="q1")
    if st.button("Submit"):
        if a == "A public safety concern":
            st.success("CORRECT. Unfortunately. 😭")
            go(2)
        else:
            st.error("Girl, do you even know us?")

elif s == 2:
    st.title("Level 2 💌")
    st.subheader("Describe one of our conversations:")
    a = st.radio("Choose wisely:", ["A 4-hour story with 17 side plots", "A short and sensible conversation", "A formal business meeting"], key="q2")
    if st.button("Submit"):
        if a == "A 4-hour story with 17 side plots":
            st.success("YOU KNOW US TOO WELL.")
            go(3)
        else:
            st.error("Try again, Chichi 😭")

elif s == 3:
    st.title("Level 3 💗")
    st.subheader("What's our most used word?")
    a = st.radio("Think carefully...", ["Literally", "Okay", "Bruh"], key="q3")
    if st.button("Lock in 🔒"):
        if a == "Bruh":
            st.success("BRUHHH. CORRECT. 😭")
            go(4)
        else:
            st.error("BRUH. HOW DID YOU GET THAT WRONG?")

# ---------- GAMES ----------
elif s == 4:
    st.title("Level 4 🎂")
    st.subheader("Blow out the candles!")
    components.html(CANDLES, height=520)
    if st.button("Next game 🎈"):
        go(5)

elif s == 5:
    st.title("Level 5 🎈")
    st.subheader("Pop the balloons!")
    components.html(BALLOONS, height=530)
    if st.button("Next game 💗"):
        go(6)

elif s == 6:
    st.title("Level 6 🧺")
    st.subheader("Catch the falling hearts!")
    components.html(HEARTS, height=570)
    if st.button("Next game 🃏"):
        go(7)

elif s == 7:
    st.title("Level 7 🃏")
    st.subheader("Memory match!")
    components.html(MEMORY, height=470)
    if st.button("Next game 💳"):
        go(8)

elif s == 8:
    st.title("Level 8 💳")
    st.subheader("Scratch the cards with your finger!")
    msgs = ["You're special 💗", "You're loved 🎀", "You're my favourite human ✨"]
    cards = "".join(
        f'<div class="card"><div class="msg">{m}</div><canvas width="260" height="110"></canvas></div>'
        for m in msgs
    )
    components.html(SCRATCH.replace("__CARDS__", cards), height=420)
    if st.button("Open final message 💗"):
        go(9)

# ---------- FINAL MESSAGE ----------
elif s == 9:
    st.balloons()
    st.markdown("<h1 style='text-align:center;'>HAPPY BIRTHDAY, CHICHI!! 💗</h1>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align:center;'> My bachaw's 14 noww jdjdygehudh😭😭. 💗</h2>", unsafe_allow_html=True)
    st.write("""
    Eight years, and now almost 9, of memories, laughter, random conversations
    and moments I'll always be grateful for.

    Thank you for being such an important part of my life.
    I hope your 14th year brings you endless happiness,
    new adventures and everything you've been wishing for.

    Never stop being your chaotic, wonderful self.

    Love you loads, Chichi.
    And I know that'll never change.
    You're def stuck with me, always and forever.🎀✌🏻😋
    """)
    st.divider()
    st.markdown("<h3 style='text-align:center;'>Made with love, just for you ♡</h3>", unsafe_allow_html=True)
    if st.button("Play again ↻"):
        go(0)
