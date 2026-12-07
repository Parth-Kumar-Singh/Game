import streamlit as st

st.set_page_config(
    page_title="CYBERFOCUS | Pomodoro Hub",
    layout="wide",
    initial_sidebar_state="collapsed"
)

hide_streamlit_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    body {background-color: #05050a;}
    </style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

app_html = r"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CyberFocus Pomodoro Hub</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            background-color: #05050a;
            color: #f8fafc;
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
            padding: 20px;
            user-select: none;
        }
        .container {
            width: 760px;
            background: rgba(10, 10, 20, 0.95);
            border: 1px solid #1e1b4b;
            border-radius: 20px;
            padding: 30px;
            box-shadow: 0 0 50px rgba(99, 102, 241, 0.15), 0 20px 40px rgba(0, 0, 0, 0.8);
        }
        .header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 24px;
            padding-bottom: 16px;
            border-bottom: 1px solid #1e1b4b;
        }
        h1 {
            font-size: 1.5rem;
            font-weight: 900;
            letter-spacing: 3px;
            background: linear-gradient(135deg, #38bdf8, #818cf8);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .mode-tabs {
            display: flex;
            gap: 8px;
            background: #09090b;
            padding: 4px;
            border-radius: 10px;
            border: 1px solid #1e1b4b;
        }
        .tab {
            background: transparent;
            color: #94a3b8;
            border: none;
            padding: 6px 14px;
            font-size: 0.8rem;
            font-weight: 700;
            border-radius: 6px;
            cursor: pointer;
            transition: all 0.2s;
        }
        .tab.active {
            background: #4f46e5;
            color: white;
            box-shadow: 0 0 15px rgba(79, 70, 229, 0.5);
        }

        /* Timer Display */
        .timer-section {
            display: flex;
            flex-direction: column;
            align-items: center;
            margin-bottom: 30px;
        }
        .time-display {
            font-size: 5rem;
            font-weight: 900;
            letter-spacing: 2px;
            font-family: monospace;
            background: linear-gradient(180deg, #ffffff, #94a3b8);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 10px 0;
            text-shadow: 0 0 30px rgba(56, 189, 248, 0.3);
        }
        .timer-controls {
            display: flex;
            gap: 12px;
        }
        .btn {
            background: #1e1b4b;
            color: #e2e8f0;
            border: 1px solid #4338ca;
            padding: 10px 24px;
            border-radius: 8px;
            font-weight: 700;
            cursor: pointer;
            transition: all 0.2s;
        }
        .btn:hover { background: #312e81; transform: translateY(-1px); }
        .btn.primary {
            background: linear-gradient(135deg, #4f46e5, #0284c7);
            border: none;
            color: white;
            box-shadow: 0 4px 15px rgba(79, 70, 229, 0.4);
        }
        .btn.primary:hover { box-shadow: 0 6px 20px rgba(79, 70, 229, 0.6); }

        /* Ambient & Tasks Grid */
        .grid-layout {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
        }
        .card {
            background: #09090b;
            border: 1px solid #1e1b4b;
            border-radius: 12px;
            padding: 18px;
        }
        .card-title {
            font-size: 0.8rem;
            font-weight: 800;
            color: #818cf8;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 12px;
        }
        
        /* Soundboard */
        .sound-list { display: flex; flex-direction: column; gap: 8px; }
        .sound-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            background: #0f1016;
            padding: 8px 12px;
            border-radius: 8px;
            border: 1px solid #1e1b4b;
            font-size: 0.85rem;
        }
        .sound-toggle {
            background: #1e1b4b;
            color: #94a3b8;
            border: none;
            padding: 4px 10px;
            border-radius: 6px;
            font-weight: 700;
            cursor: pointer;
            font-size: 0.75rem;
        }
        .sound-toggle.active {
            background: #10b981;
            color: white;
            box-shadow: 0 0 10px rgba(16, 185, 129, 0.4);
        }

        /* Tasks */
        .task-input-box {
            display: flex;
            gap: 8px;
            margin-bottom: 10px;
        }
        input[type="text"] {
            flex: 1;
            background: #0f1016;
            border: 1px solid #1e1b4b;
            border-radius: 6px;
            padding: 6px 10px;
            color: white;
            font-size: 0.85rem;
        }
        input[type="text"]:focus { outline: none; border-color: #4f46e5; }
        .task-list {
            max-height: 120px;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
            gap: 6px;
        }
        .task-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            background: #0f1016;
            padding: 6px 10px;
            border-radius: 6px;
            font-size: 0.85rem;
            border: 1px solid #1e1b4b;
        }
        .task-item.completed span { text-decoration: line-through; opacity: 0.5; }
        .task-del { color: #f43f5e; background: none; border: none; cursor: pointer; font-size: 0.8rem; }
    </style>
</head>
<body>

<div class="container">
    <div class="header">
        <h1>CYBERFOCUS</h1>
        <div class="mode-tabs">
            <button class="tab active" id="tab-work" onclick="setMode('work', 25)">Focus (25m)</button>
            <button class="tab" id="tab-short" onclick="setMode('short', 5)">Short Break (5m)</button>
            <button class="tab" id="tab-long" onclick="setMode('long', 15)">Long Break (15m)</button>
        </div>
    </div>

    <div class="timer-section">
        <div class="time-display" id="timer-text">25:00</div>
        <div class="timer-controls">
            <button class="btn primary" id="start-btn" onclick="toggleTimer()">START TIMER</button>
            <button class="btn" onclick="resetTimer()">RESET</button>
        </div>
    </div>

    <div class="grid-layout">
        <!-- Ambient Sound Generator -->
        <div class="card">
            <div class="card-title">Cyber Ambient Synth</div>
            <div class="sound-list">
                <div class="sound-item">
                    <span>Cyber Rain Storm</span>
                    <button class="sound-toggle" id="snd-rain" onclick="toggleSound('rain')">PLAY</button>
                </div>
                <div class="sound-item">
                    <span>Neon Drone Hum</span>
                    <button class="sound-toggle" id="snd-drone" onclick="toggleSound('drone')">PLAY</button>
                </div>
            </div>
        </div>

        <!-- Task Checklist -->
        <div class="card">
            <div class="card-title">Mission Checklist</div>
            <div class="task-input-box">
                <input type="text" id="task-input" placeholder="Add task..." onkeypress="if(event.key==='Enter')addTask()">
                <button class="btn" onclick="addTask()" style="padding: 6px 12px; font-size: 0.8rem;">+</button>
            </div>
            <div class="task-list" id="task-list"></div>
        </div>
    </div>
</div>

<script>
    let audioCtx = null;
    let timerInterval = null;
    let timeLeft = 25 * 60;
    let isRunning = false;
    let currentMode = 'work';

    // Ambient Audio State
    let rainNode = null, rainGain = null;
    let droneOsc = null, droneGain = null;

    function initAudio() {
        if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
        if (audioCtx.state === 'suspended') audioCtx.resume();
    }

    function formatTime(seconds) {
        const m = Math.floor(seconds / 60).toString().padStart(2, '0');
        const s = (seconds % 60).toString().padStart(2, '0');
        return `${m}:${s}`;
    }

    function updateDisplay() {
        document.getElementById('timer-text').innerText = formatTime(timeLeft);
        document.title = `${formatTime(timeLeft)} - CyberFocus`;
    }

    function setMode(mode, minutes) {
        clearInterval(timerInterval);
        isRunning = false;
        currentMode = mode;
        timeLeft = minutes * 60;
        document.getElementById('start-btn').innerText = 'START TIMER';
        document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
        document.getElementById(`tab-${mode}`).classList.add('active');
        updateDisplay();
    }

    function toggleTimer() {
        initAudio();
        const btn = document.getElementById('start-btn');
        if (isRunning) {
            clearInterval(timerInterval);
            isRunning = false;
            btn.innerText = 'RESUME TIMER';
        } else {
            isRunning = true;
            btn.innerText = 'PAUSE TIMER';
            timerInterval = setInterval(() => {
                if (timeLeft > 0) {
                    timeLeft--;
                    updateDisplay();
                } else {
                    clearInterval(timerInterval);
                    isRunning = false;
                    btn.innerText = 'START TIMER';
                    alert('Session complete! Great focus.');
                }
            }, 1000);
        }
    }

    function resetTimer() {
        clearInterval(timerInterval);
        isRunning = false;
        document.getElementById('start-btn').innerText = 'START TIMER';
        if (currentMode === 'work') timeLeft = 25 * 60;
        else if (currentMode === 'short') timeLeft = 5 * 60;
        else timeLeft = 15 * 60;
        updateDisplay();
    }

    // Ambient Sound Generator using Web Audio API
    function toggleSound(type) {
        initAudio();
        if (type === 'rain') {
            const btn = document.getElementById('snd-rain');
            if (rainGain) {
                rainGain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 0.5);
                setTimeout(() => { rainNode.stop(); rainNode = null; rainGain = null; }, 500);
                btn.classList.remove('active');
                btn.innerText = 'PLAY';
            } else {
                const bufferSize = audioCtx.sampleRate * 2;
                const buffer = audioCtx.createBuffer(1, bufferSize, audioCtx.sampleRate);
                const data = buffer.getChannelData(0);
                for (let i = 0; i < bufferSize; i++) data[i] = Math.random() * 2 - 1;
                rainNode = audioCtx.createBufferSource();
                rainNode.buffer = buffer;
                rainNode.loop = true;
                const filter = audioCtx.createBiquadFilter();
                filter.type = 'lowpass';
                filter.frequency.value = 1000;
                rainGain = audioCtx.createGain();
                rainGain.gain.setValueAtTime(0.15, audioCtx.currentTime);
                rainNode.connect(filter);
                filter.connect(rainGain);
                rainGain.connect(audioCtx.destination);
                rainNode.start();
                btn.classList.add('active');
                btn.innerText = 'STOP';
            }
        } else if (type === 'drone') {
            const btn = document.getElementById('snd-drone');
            if (droneGain) {
                droneGain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 0.5);
                setTimeout(() => { droneOsc.stop(); droneOsc = null; droneGain = null; }, 500);
                btn.classList.remove('active');
                btn.innerText = 'PLAY';
            } else {
                droneOsc = audioCtx.createOscillator();
                droneOsc.type = 'sawtooth';
                droneOsc.frequency.setValueAtTime(55, audioCtx.currentTime); // A1 note
                const filter = audioCtx.createBiquadFilter();
                filter.type = 'lowpass';
                filter.frequency.value = 180;
                droneGain = audioCtx.createGain();
                droneGain.gain.setValueAtTime(0.08, audioCtx.currentTime);
                droneOsc.connect(filter);
                filter.connect(droneGain);
                droneGain.connect(audioCtx.destination);
                droneOsc.start();
                btn.classList.add('active');
                btn.innerText = 'STOP';
            }
        }
    }

    // Task Manager
    let tasks = [
        { text: "Review project roadmap", done: true },
        { text: "Deploy app to Streamlit Cloud", done: false }
    ];

    function renderTasks() {
        const list = document.getElementById('task-list');
        list.innerHTML = '';
        tasks.forEach((t, idx) => {
            const item = document.createElement('div');
            item.className = `task-item ${t.done ? 'completed' : ''}`;
            item.innerHTML = `
                <span onclick="toggleTask(${idx})" style="cursor:pointer; flex:1;">${t.text}</span>
                <button class="task-del" onclick="deleteTask(${idx})">×</button>
            `;
            list.appendChild(item);
        });
    }

    function addTask() {
        const input = document.getElementById('task-input');
        if (!input.value.trim()) return;
        tasks.push({ text: input.value.trim(), done: false });
        input.value = '';
        renderTasks();
    }

    function toggleTask(idx) {
        tasks[idx].done = !tasks[idx].done;
        renderTasks();
    }

    function deleteTask(idx) {
        tasks.splice(idx, 1);
        renderTasks();
    }

    renderTasks();
    updateDisplay();
</script>
</body>
</html>
"""

st.components.v1.html(app_html, height=720, scrolling=False)
