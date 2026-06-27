from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Happy Birthday!</title>

<style>
*{
    margin:0;
    padding:0;
    box-sizing:border-box;
}

body{
    font-family: Arial, sans-serif;
    background: linear-gradient(135deg,#ff6b6b,#ff9ff3,#54a0ff);
    min-height:100vh;
    display:flex;
    justify-content:center;
    align-items:center;
    overflow:hidden;
    padding:20px;
}

.card{
    background:rgba(255,255,255,0.15);
    backdrop-filter: blur(10px);
    padding:30px;
    border-radius:20px;
    text-align:center;
    color:white;
    width:100%;
    max-width:400px;
    box-shadow:0 10px 30px rgba(0,0,0,0.2);
}

h1{
    font-size:2.5rem;
    margin-bottom:15px;
}

.message{
    font-size:1.2rem;
    line-height:1.6;
}

.emoji{
    font-size:3rem;
    animation:bounce 1s infinite;
}

@keyframes bounce{
    0%,100%{transform:translateY(0);}
    50%{transform:translateY(-10px);}
}

canvas{
    position:fixed;
    top:0;
    left:0;
    pointer-events:none;
}
</style>
</head>
<body>

<canvas id="confetti"></canvas>

<div class="card">
    <div class="emoji">🎂</div>
    <h1>Happy Birthday!</h1>
    <div class="message">
        Wishing you a day filled with happiness, love,
        laughter and lots of cake! 🎉✨<br><br>
        May all your dreams come true!
    </div>
</div>

<script>
const canvas = document.getElementById('confetti');
const ctx = canvas.getContext('2d');

function resize(){
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
}
resize();
window.addEventListener('resize', resize);

const pieces = [];

for(let i=0;i<200;i++){
    pieces.push({
        x:Math.random()*canvas.width,
        y:Math.random()*canvas.height,
        r:Math.random()*6+2,
        d:Math.random()*200,
        color:`hsl(${Math.random()*360},100%,50%)`,
        tilt:Math.random()*10
    });
}

function draw(){
    ctx.clearRect(0,0,canvas.width,canvas.height);

    pieces.forEach(p=>{
        ctx.beginPath();
        ctx.fillStyle=p.color;
        ctx.arc(p.x,p.y,p.r,0,Math.PI*2);
        ctx.fill();

        p.y += 2;
        p.x += Math.sin(p.d);

        if(p.y>canvas.height){
            p.y=-10;
            p.x=Math.random()*canvas.width;
        }
    });

    requestAnimationFrame(draw);
}

draw();
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(debug=True)