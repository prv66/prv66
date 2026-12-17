
from flask import Flask, send_from_directory

app = Flask(__name__)

@app.route("/")
def home():
    return """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#050816">
<meta name="description" content="Official personal portfolio of Prabhuram Virach - PRV 66">
<title>PRV 66 | Prabhuram Virach</title>

<style>
*{margin:0;padding:0;box-sizing:border-box}
html{scroll-behavior:smooth}
body{
 background:#050816;
 color:white;
 font-family:Arial,sans-serif;
 overflow-x:hidden;
}
#particles{
 position:fixed;inset:0;
 width:100%;height:100%;
 z-index:-1;
 pointer-events:none;
}
nav{
 position:sticky;top:0;
 z-index:10;
 background:#080d1dee;
 border-bottom:1px solid #00e5ff55;
 display:flex;
 justify-content:center;
 flex-wrap:wrap;
 gap:25px;
 padding:20px 10px;
}
nav a{
 color:white;text-decoration:none;
 font-size:14px;
 transition:.3s;
}
nav a:hover{color:#00e5ff}
.hero{
 min-height:90vh;
 display:flex;
 flex-direction:column;
 align-items:center;
 justify-content:center;
 text-align:center;
 padding:60px 15px;
}
.logo{
 font-size:clamp(65px,15vw,110px);
 font-weight:900;
 color:#00e5ff;
 text-shadow:
 2px 2px #008ca0,
 4px 4px #006778,
 6px 6px #004956,
 0 0 25px #00e5ff,
 0 0 55px #00e5ff;
 animation:glow 2s infinite alternate;
}
@keyframes glow{
 from{filter:brightness(.8)}
 to{filter:brightness(1.5)}
}
.hero h2{
 font-size:clamp(23px,5vw,38px);
 margin:25px 0;
 color:#00e5ff;
}
.tagline{color:#bbb;font-size:18px}
.profile{
 width:210px;height:210px;
 object-fit:cover;
 object-position:center;
 border-radius:50%;
 border:5px solid #00e5ff;
 box-shadow:0 0 30px #00e5ff99;
 margin:35px 0;
 transition:.4s;
}
.profile:hover{
 transform:scale(1.08) rotate(3deg);
 box-shadow:0 0 55px #00e5ff;
}
.btn{
 display:inline-block;
 padding:15px 25px;
 margin:10px;
 border-radius:30px;
 background:#00e5ff;
 color:#001018;
 text-decoration:none;
 font-weight:bold;
 transition:.3s;
}
.btn:hover{transform:translateY(-5px);box-shadow:0 0 25px #00e5ff}
.instagram{background:#d946ef;color:white}
section{
 padding:75px 18px;
 text-align:center;
 scroll-margin-top:65px;
}
.section-title{
 font-size:32px;
 color:#00e5ff;
 margin-bottom:30px;
}
.card{
 max-width:650px;
 margin:auto;
 padding:30px 22px;
 background:#101a30eF;
 border:1px solid #00e5ff55;
 border-radius:22px;
 box-shadow:0 0 25px #00e5ff18;
}
.card p{
 color:#ddd;
 font-size:17px;
 line-height:1.8;
}
.skills{
 display:flex;
 flex-wrap:wrap;
 justify-content:center;
 gap:12px;
 margin-top:25px;
}
.skill{
 padding:12px 18px;
 border:1px solid #00e5ff88;
 border-radius:25px;
 color:#00e5ff;
 background:#08182a;
}
footer{
 padding:30px 15px;
 text-align:center;
 color:#aaa;
 border-top:1px solid #00e5ff44;
 line-height:2;
}
footer strong{color:#00e5ff}
@media(max-width:450px){
 nav{gap:17px}
 nav a{font-size:12px}
 .profile{width:185px;height:185px}
}
</style>
</head>

<body>
<canvas id="particles"></canvas>

<nav>
<a href="#home">HOME</a>
<a href="#about">ABOUT</a>
<a href="#skills">SKILLS</a>
<a href="#contact">CONTACT</a>
</nav>

<header class="hero" id="home">
<div class="logo">PRV 66</div>
<h2>PRABHURAM VIRACH</h2>
<p class="tagline">WELCOME TO MY OFFICIAL WORLD</p>

<img class="profile" src="/photo.png"
alt="Prabhuram Virach Profile Photo">

<h2>WELCOME TO PRV 66</h2>
<p class="tagline">Dream Big. Work Hard. Stay Unique.</p>

<a class="btn" href="#about">EXPLORE MORE</a>
</header>

<section id="about">
<div class="card">
<h2 class="section-title">ABOUT ME</h2>
<h2>PRABHURAM VIRACH</h2>
<p>
Namaste! I am Prabhuram Virach.
Welcome to my personal space, PRV 66.
I believe in dreaming big, learning new things
and moving forward with confidence.
</p>
<p>
This is my official digital identity where
I share my journey, creativity and passion.
</p>
</div>
</section>

<section id="skills">
<div class="card">
<h2 class="section-title">MY INTERESTS</h2>
<p>Always Learning. Always Growing.</p>
<div class="skills">
<span class="skill">Technology</span>
<span class="skill">Creativity</span>
<span class="skill">Web Development</span>
<span class="skill">New Ideas</span>
<span class="skill">Digital World</span>
</div>
</div>
</section>

<section id="contact">
<div class="card">
<h2 class="section-title">CONTACT ME</h2>
<p>Let's connect and stay in touch!</p>

<a class="btn"
href="https://wa.me/919680370991"
target="_blank" rel="noopener">
WHATSAPP
</a>

<a class="btn instagram"
href="https://www.instagram.com/prv_66_/"
target="_blank" rel="noopener">
INSTAGRAM
</a>
</div>
</section>

<footer>
<strong>PRV 66</strong>
<p>Official Website of Prabhuram Virach</p>
<p>© 2026 PRV 66. All Rights Reserved.</p>
<p>Made with ❤️</p>
</footer>

<script>
const canvas=document.getElementById("particles");
const ctx=canvas.getContext("2d");
let dots=[];

function resize(){
 canvas.width=innerWidth;
 canvas.height=innerHeight;
 dots=Array.from({length:65},()=>({
 x:Math.random()*canvas.width,
 y:Math.random()*canvas.height,
 r:Math.random()*2+1,
 dx:(Math.random()-.5)*.65,
 dy:(Math.random()-.5)*.65
 }));
}
function animate(){
 ctx.clearRect(0,0,canvas.width,canvas.height);
 dots.forEach(p=>{
  p.x+=p.dx;
  p.y+=p.dy;
  if(p.x<0||p.x>canvas.width)p.dx*=-1;
  if(p.y<0||p.y>canvas.height)p.dy*=-1;
  ctx.beginPath();
  ctx.arc(p.x,p.y,p.r,0,Math.PI*2);
  ctx.fillStyle="#00e5ff";
  ctx.shadowBlur=12;
  ctx.shadowColor="#00e5ff";
  ctx.fill();
 });
 requestAnimationFrame(animate);
}
resize();
window.addEventListener("resize",resize);
animate();
</script>
</body>
</html>
"""

@app.route("/photo.png")
def photo():
    return send_from_directory(".", "photo.png")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

