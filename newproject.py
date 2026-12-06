
from flask import Flask, render_template_string

app = Flask(__name__)

HER_NAME = "My Princess"
YOUR_NAME = "Your Love"

HTML = r"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Our Little Love Story ❤️</title>

<style>
@import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Poppins:wght@400;500;600;700&display=swap');

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body {
    min-height: 100vh;
    font-family: 'Poppins', sans-serif;
    background: linear-gradient(135deg,#ffe0ec,#ffc1da,#f5d9ff);
    background-size: 300% 300%;
    animation: bg 10s infinite alternate;
    color: #a83260;
    overflow-x: hidden;
}

@keyframes bg {
    to { background-position: 100% 100%; }
}

.container {
    width: 92%;
    max-width: 700px;
    margin: auto;
    padding: 55px 12px;
    text-align: center;
    position: relative;
    z-index: 2;
}

.card {
    background: rgba(255,255,255,.82);
    border: 2px solid white;
    border-radius: 28px;
    padding: 35px 20px;
    box-shadow: 0 12px 40px #d84c8730;
    margin-top: 25px;
}

h1 {
    font-family: 'Great Vibes', cursive;
    font-size: clamp(48px,10vw,75px);
    color: #e04486;
    margin-bottom: 15px;
}

h2 {
    font-size: 25px;
    margin-bottom: 20px;
}

p {
    line-height: 1.9;
    font-size: 16px;
}

.stickers {
    font-size: 34px;
    margin: 15px;
    animation: bounce 2s infinite;
}

@keyframes bounce {
    50% { transform: translateY(-10px); }
}

button {
    background: linear-gradient(135deg,#ff4d91,#d63384);
    color: white;
    border: none;
    padding: 14px 26px;
    border-radius: 35px;
    font-size: 15px;
    font-weight: 600;
    cursor: pointer;
    margin: 10px;
    box-shadow: 0 6px 20px #d6338450;
    transition: .25s;
}

button:hover {
    transform: scale(1.06);
}

.secondary {
    background: linear-gradient(135deg,#b86bdc,#8c43b5);
}

.screen {
    display: none;
    animation: appear .7s ease;
}

.screen.active {
    display: block;
}

@keyframes appear {
    from {opacity:0; transform:translateY(25px);}
    to {opacity:1; transform:translateY(0);}
}

#noBtn {
    position: relative;
    background: #777;
    transition: left .2s, top .2s;
    z-index: 10;
}

.choices {
    min-height: 100px;
    position: relative;
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    align-items: center;
}

.heart {
    position: fixed;
    bottom: -50px;
    pointer-events: none;
    z-index: 1;
    animation: float 8s linear forwards;
}

@keyframes float {
    to {
        transform: translateY(-110vh) rotate(360deg);
        opacity: 0;
    }
}

/* Calendar */

.calendar {
    display: grid;
    grid-template-columns: repeat(7,1fr);
    gap: 6px;
    margin: 20px auto;
}

.weekday, .date {
    padding: 12px 2px;
    border-radius: 12px;
    font-size: 13px;
    min-width: 0;
}

.weekday {
    background: #e75480;
    color: white;
    font-weight: bold;
}

.date {
    background: #fff0f5;
    color: #a83260;
    border: 1px solid #ffd0e2;
    box-shadow: none;
    margin: 0;
}

.date.selected {
    background: #e75480;
    color: white;
}

.date:hover {
    background: #ffb3d0;
}

.date:disabled {
    opacity: .45;
    cursor: not-allowed;
}

/* Letter */

.envelope {
    font-size: 105px;
    cursor: pointer;
    display: inline-block;
    animation: bounce 2s infinite;
}

.secret {
    display: none;
    background: #fff3f8;
    border: 2px dashed #ef91b8;
    border-radius: 20px;
    padding: 25px;
    margin-top: 25px;
    animation: appear 1s;
}

.secret.open {
    display: block;
}

input {
    width: 100%;
    max-width: 350px;
    padding: 14px;
    border-radius: 15px;
    border: 2px solid #f1a5c4;
    font-family: inherit;
    color: #a83260;
    outline: none;
    margin: 15px auto;
}

footer {
    padding: 30px;
    text-align: center;
}

@media(max-width:450px) {
    .card { padding: 25px 12px; }
    .weekday,.date { font-size: 11px; }
    .date { padding: 11px 1px; }
}
</style>
</head>

<body>

<div class="container">

<div class="stickers">💗 🦋 🌷 🎀 🧸</div>

<!-- QUESTION 1 -->

<section class="screen active" id="s1">

    <h1>Hey My Love! 💋</h1>

    <div class="card">

        <h2>Do You Love Me? 🥺❤️</h2>

        <p>
            Be honest, my princess...
            <br>
            My little heart is waiting for your answer! 💗
        </p>

        <div class="choices" id="choiceArea">

            <button onclick="go(2)">YES! ❤️</button>

            <button id="noBtn"
                onmouseenter="runAway()"
                ontouchstart="runAway()">
                NO 🙄
            </button>

        </div>

        <p id="noMessage">Choose carefully hehe! 😈💕</p>

    </div>

</section>


<!-- QUESTION 2 -->

<section class="screen" id="s2">

    <h1>Hehehe! 🥰</h1>

    <div class="card">

        <h2>How Much Do You Love Me? 💞</h2>

        <p>Choose your answer, sweetheart!</p>

        <div style="margin-top:25px">

            <button class="secondary" disabled
                style="opacity:.45;cursor:not-allowed">
                Not Much 😒
            </button>

            <br>

            <button class="secondary" disabled
                style="opacity:.45;cursor:not-allowed">
                So Much 🥹
            </button>

            <br>

            <button onclick="go(3)">
                VERY MUCH!!! ❤️😘
            </button>

        </div>

        <p>There is only ONE correct answer! 😂💗</p>

    </div>

</section>


<!-- QUESTION 3 -->

<section class="screen" id="s3">

    <h1>Our Meeting! 🌹</h1>

    <div class="card">

        <h2>When Are We Meeting? 🥹</h2>

        <p>
            Pick a special day from December!
            <br>
            I can't wait to see you! 💋
        </p>

        <h2 style="margin-top:20px">December 2026 📅</h2>

        <div class="calendar" id="calendar"></div>

        <p id="meetingDate">Select your favourite date ❤️</p>

        <button onclick="go(4)">Continue 💗</button>

    </div>

</section>


<!-- QUESTION 4 -->

<section class="screen" id="s4">

    <h1>One More Thing! 💕</h1>

    <div class="card">

        <h2>Where Are We Meeting? 🌷</h2>

        <p>
            Tell me where our beautiful
            meeting is going to happen!
        </p>

        <div class="stickers">🏞️ ☕ 🌹 🏙️</div>

        <input id="place"
            placeholder="Our special meeting place...">

        <br>

        <button onclick="savePlace()">
            That's Our Place! ❤️
        </button>

        <p id="placeError"></p>

    </div>

</section>


<!-- QUESTION 5 -->

<section class="screen" id="s5">

    <h1>A Secret For You! 💌</h1>

    <div class="card">

        <h2>Someone Has Wrapped A Message! 🎀</h2>

        <p>
            A tiny message, with a very big feeling.
            <br>
            Tap the gift to unwrap it! 🥹
        </p>

        <div class="envelope" onclick="openSecret()"
            id="envelope">
            🎁
        </div>

        <div class="secret" id="secret">

            <h2>My Favourite Person ❤️</h2>

            You are one of the most beautiful
            parts of my life.

            Every moment with you is precious.

            I wish I could pause time whenever
            I am with you.

            You make my ordinary days special,
            and my heart happier than words
            can explain.

            <br><br>

            This is just a small reminder
            that someone loves you SO MUCH! 💋

            <br><br>

            <button onclick="go(6)">
                Unlock One More Memory 🥹
            </button>

        </div>

    </div>

</section>


<!-- QUESTION 6 -->

<section class="screen" id="s6">

    <h1>Our First Memory! 🦋</h1>

    <div class="card">

        <h2>When Did We First Meet? 🥺</h2>

        <p>
            Let's see if you remember
            our special day!
            <br><br>
            Select the date below. 📅
        </p>

        <input type="date" id="firstDate">

        <br>

        <button onclick="checkFirstDate()">
            Submit My Answer 💗
        </button>

        <p id="dateResult"></p>

    </div>

</section>


<!-- FINAL LOVE LETTER -->

<section class="screen" id="s7">

    <h1>My Forever Love! ❤️</h1>

    <div class="card">

        <div class="stickers">💋 💍 🌹 🧸 💗</div>

        <h2>Congratulations, My Princess! 🥹</h2>

        <p>
            You have unlocked my heart!
            <br>
            And now I have something to tell you...
        </p>

        <div class="envelope" onclick="openLetter()">
            💌
        </div>

        <p>Tap the letter to open your final surprise.</p>

        <div class="secret" id="loveLetter">

            <h1>I LOVE YOU! ❤️</h1>

            <h2>My Dearest Princess, 💋</h2>

            I don't know how to explain how much
            you mean to me, but I want you to know
            that you are incredibly special.

            Your smile is my favourite sight.
            Your happiness is something I always
            wish for.

            Every conversation, every little moment,
            every laugh and every memory with you
            means so much to me.

            I may not be perfect, and I may not
            always have the perfect words,
            but one thing I know for sure:

            I am so lucky to have you in my life.

            I want more memories, more laughter,
            more hugs, more kisses and more
            beautiful days together.

            I hope we get to meet soon,
            hold each other close and create
            memories that last forever.

            Thank you for being my favourite person.

            I LOVE YOU MORE THAN WORDS CAN SAY!

            <br><br>

            Forever yours,

            <h2>{{ your_name }} 💋</h2>

            <div class="stickers">
                😘 💋 ❤️ 💞 🥰
            </div>

            <h1>MUAAAHHH! 💋💋💋</h1>

        </div>

    </div>

</section>


</div>

<footer>
    Made with endless love ❤️
    <br>
    Only for {{ her_name }} 💗
</footer>


<script>

// PAGE NAVIGATION

function go(number) {

    document.querySelectorAll(".screen").forEach(
        screen => screen.classList.remove("active")
    );

    document.getElementById("s" + number)
        .classList.add("active");

    window.scrollTo({
        top: 0,
        behavior: "smooth"
    });
}


// FLYING NO BUTTON

let noCount = 0;

function runAway() {

    const btn = document.getElementById("noBtn");
    const area = document.getElementById("choiceArea");

    noCount++;

    const maxX = Math.max(0, area.clientWidth - btn.offsetWidth);
    const maxY = Math.max(0, area.clientHeight - btn.offsetHeight);

    btn.style.position = "absolute";
    btn.style.left = Math.random() * maxX + "px";
    btn.style.top = Math.random() * maxY + "px";

    document.getElementById("noMessage").innerText =
        noCount > 3
        ? "Hahaha! You can't say NO to me! 😭❤️"
        : "Oops! The NO button ran away! 😂💗";

}


// FLOATING HEARTS

const emojis = [
    "❤️","💕","💗","💖","💘",
    "💋","😘","🌹","🦋","🎀","✨"
];

function heart() {

    const el = document.createElement("div");

    el.className = "heart";

    el.innerText =
        emojis[Math.floor(Math.random()*emojis.length)];

    el.style.left = Math.random()*100 + "vw";
    el.style.fontSize = (20+Math.random()*20)+"px";
    el.style.animationDuration = (5+Math.random()*5)+"s";

    document.body.appendChild(el);

    setTimeout(()=>el.remove(),10000);

}

setInterval(heart,450);


// DECEMBER 2026 CALENDAR

const calendar = document.getElementById("calendar");

const weekdays = ["SUN","MON","TUE","WED","THU","FRI","SAT"];

weekdays.forEach(day => {

    let el = document.createElement("div");

    el.className = "weekday";
    el.innerText = day;

    calendar.appendChild(el);

});

const firstDay = new Date(2026,11,1).getDay();
const totalDays = 31;

for(let i=0;i<firstDay;i++) {
    calendar.appendChild(document.createElement("div"));
}

let selectedDate = null;

for(let day=1;day<=totalDays;day++) {

    let btn = document.createElement("button");

    btn.className = "date";
    btn.innerText = day;

    btn.onclick = function() {

        document.querySelectorAll(".date")
            .forEach(b=>b.classList.remove("selected"));

        btn.classList.add("selected");

        selectedDate = day;

        document.getElementById("meetingDate").innerText =
            "Our meeting date: December " + day + ", 2026 ❤️";

    };

    calendar.appendChild(btn);

}


// MEETING DATE CHECK

const continueButton = document.querySelector("#s3 .card > button");

continueButton.onclick = function() {

    if(!selectedDate) {
        alert("Choose a date first, sweetheart! 🥺");
        return;
    }

    go(4);

};


// PLACE

function savePlace() {

    const place = document.getElementById("place").value.trim();

    if(place.length < 2) {

        document.getElementById("placeError").innerText =
            "Please tell me our special place! 🥹";

        return;

    }

    go(5);

}


// OPEN GIFT

function openSecret() {

    document.getElementById("secret").classList.add("open");

    document.getElementById("envelope").innerText = "💝";

    for(let i=0;i<15;i++) {
        setTimeout(heart,i*100);
    }

}


// FIRST MEETING DATE

function checkFirstDate() {

    const date = document.getElementById("firstDate").value;

    const result = document.getElementById("dateResult");

    if(date === "2026-11-20") {

        result.innerHTML =
            "CORRECT!!! 🥹❤️ You remember our special day!";

        result.style.color = "#d63384";

        setTimeout(()=>go(7),1800);

    } else {

        result.innerHTML =
            "Awww! Try again, my love! 💗";

    }

}


// FINAL LOVE LETTER

function openLetter() {

    document.getElementById("loveLetter")
        .classList.add("open");

    for(let i=0;i<30;i++) {
        setTimeout(heart,i*100);
    }

}

</script>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(
        HTML,
        her_name=HER_NAME,
        your_name=YOUR_NAME
    )


if __name__ == "__main__":
    app.run(debug=True)
