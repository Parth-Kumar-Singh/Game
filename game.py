import streamlit as st

st.set_page_config(
    page_title="CYBERFOCUS PRO | Productivity Workstation",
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
    <title>CyberFocus Pro Workstation</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            background-color: #05050a;
            color: #f8fafc;
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
            display: flex;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
            padding: 20px;
            user-select: none;
        }
        .dashboard {
            width: 980px;
            max-width: 100%;
            background: rgba(10, 11, 20, 0.96);
            border: 1px solid #1e1b4b;
            border-radius: 20px;
            padding: 26px;
            box-shadow: 0 0 60px rgba(79, 70, 229, 0.14), 0 25px 50px rgba(0, 0, 0, 0.85);
            display: flex;
            flex-direction: column;
            gap: 20px;
        }
        .top-bar {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding-bottom: 16px;
            border-bottom: 1px solid #1e1b4b;
            flex-wrap: wrap;
            gap: 12px;
        }
        .brand {
            display: flex;
            align-items: center;
            gap: 12px;
        }
        h1 {
            font-size: 1.45rem;
            font-weight: 900;
            letter-spacing: 3px;
            background: linear-gradient(135deg, #38bdf8, #818cf8, #c084fc);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .badge {
            background: rgba(79, 70, 229, 0.2);
            border: 1px solid #4f46e5;
            color: #a5b4fc;
            font-size: 0.7rem;
            font-weight: 800;
            padding: 3px 8px;
            border-radius: 6px;
            letter-spacing: 1px;
        }
        .stats-bar {
            display: flex;
            gap: 20px;
            background: #09090f;
            padding: 8px 16px;
            border-radius: 10px;
            border: 1px solid #1e1b4b;
        }
        .stat-item {
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        .stat-val {
            font-size: 1rem;
            font-weight: 800;
            color: #38bdf8;
        }
        .stat-lbl {
            font-size: 0.65rem;
            color: #64748b;
            text-transform: uppercase;
            letter-spacing: 0.8px;
        }

        /* Main Grid */
        .main-grid {
            display: grid;
            grid-template-columns: 1.05fr 1fr;
            gap: 20px;
        }
        .panel {
            background: #090910;
            border: 1px solid #1e1b4b;
            border-radius: 14px;
            padding: 20px;
            display: flex;
            flex-direction: column;
        }
        .panel-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 14px;
        }
        .panel-title {
            font-size: 0.78rem;
            font-weight: 800;
            color: #818cf8;
            text-transform: uppercase;
            letter-spacing: 1.2px;
        }

        /* Mode Tabs */
        .mode-tabs {
            display: flex;
            gap: 6px;
            background: #05050a;
            padding: 4px;
            border-radius: 10px;
            border: 1px solid #1e1b4b;
            margin-bottom: 18px;
        }
        .tab {
            flex: 1;
            background: transparent;
            color: #94a3b8;
            border: none;
            padding: 7px 10px;
            font-size: 0.78rem;
            font-weight: 700;
            border-radius: 7px;
            cursor: pointer;
            transition: all 0.2s;
        }
        .tab.active {
            background: #4f46e5;
            color: white;
            box-shadow: 0 0 14px rgba(79, 70, 229, 0.45);
        }

        /* Circular Timer */
        .ring-wrapper {
            position: relative;
            width: 220px;
            height: 220px;
            margin: 6px auto 18px auto;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        svg.progress-ring {
            transform: rotate(-90deg);
            width: 220px;
            height: 220px;
        }
        .ring-bg {
            fill: none;
            stroke: #1e1b4b;
            stroke-width: 8;
        }
        .ring-fill {
            fill: none;
            stroke: url(#cyberGrad);
            stroke-width: 8;
            stroke-linecap: round;
            transition: stroke-dashoffset 0.4s ease;
        }
        .timer-center {
            position: absolute;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        .time-text {
            font-size: 3.1rem;
            font-weight: 900;
            font-family: monospace;
            color: #f8fafc;
            letter-spacing: 1px;
        }
        .session-label {
            font-size: 0.72rem;
            color: #38bdf8;
            font-weight: 700;
            letter-spacing: 1.5px;
            text-transform: uppercase;
            margin-top: 2px;
        }

        .controls-row {
            display: flex;
            gap: 10px;
            justify-content: center;
            margin-bottom: 16px;
        }
        .btn {
            background: #1e1b4b;
            color: #e2e8f0;
            border: 1px solid #3730a3;
            padding: 9px 18px;
            border-radius: 8px;
            font-weight: 700;
            font-size: 0.82rem;
            cursor: pointer;
            transition: all 0.15s;
        }
        .btn:hover { background: #312e81; }
        .btn.primary {
            background: linear-gradient(135deg, #4f46e5, #0284c7);
            border: none;
            color: white;
            padding: 9px 26px;
            box-shadow: 0 4px 15px rgba(79, 70, 229, 0.4);
        }
        .btn.primary:hover { transform: translateY(-1px); }

        .custom-time-row {
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 8px;
            font-size: 0.78rem;
            color: #64748b;
            padding-top: 10px;
            border-top: 1px solid #151433;
        }
        .custom-time-row input {
            width: 54px;
            background: #05050a;
            border: 1px solid #1e1b4b;
            color: #38bdf8;
            font-weight: 700;
            padding: 4px 6px;
            border-radius: 6px;
            text-align: center;
        }

        /* Sound Mixer */
        .sound-grid {
            display: flex;
            flex-direction: column;
            gap: 10px;
            margin-bottom: 18px;
        }
        .sound-row {
            display: grid;
            grid-template-columns: 125px 1fr 56px;
            align-items: center;
            gap: 10px;
            background: #0d0e17;
            padding: 8px 12px;
            border-radius: 8px;
            border: 1px solid #1e1b4b;
            font-size: 0.82rem;
        }
        .sound-row input[type=range] {
            width: 100%;
            accent-color: #38bdf8;
            cursor: pointer;
        }
        .snd-btn {
            background: #1e1b4b;
            color: #94a3b8;
            border: none;
            padding: 4px 8px;
            border-radius: 5px;
            font-size: 0.7rem;
            font-weight: 800;
            cursor: pointer;
        }
        .snd-btn.on {
            background: #10b981;
            color: #05050a;
            box-shadow: 0 0 10px rgba(16, 185, 129, 0.4);
        }

        /* Task List */
        .task-form {
            display: flex;
            gap: 6px;
            margin-bottom: 10px;
        }
        .task-form input[type=text] {
            flex: 1;
            background: #05050a;
            border: 1px solid #1e1b4b;
            border-radius: 7px;
            padding: 7px 10px;
            color: #f8fafc;
            font-size: 0.82rem;
        }
        .task-form input[type=text]:focus { outline: none; border-color: #4f46e5; }
        .task-form select {
            background: #05050a;
            border: 1px solid #1e1b4b;
            color: #94a3b8;
            border-radius: 7px;
            padding: 0 8px;
            font-size: 0.75rem;
        }
        .task-list {
            max-height: 145px;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
            gap: 6px;
            margin-bottom: 14px;
        }
        .task-item {
            display: flex;
            align-items: center;
            justify-content: space-between;
            background: #0d0e17;
            padding: 7px 10px;
            border-radius: 7px;
            border: 1px solid #1e1b4b;
            font-size: 0.82rem;
            gap: 8px;
        }
        .task-item.done .t-text {
            text-decoration: line-through;
            opacity: 0.45;
        }
        .prio-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            flex-shrink: 0;
        }
        .prio-high { background: #f43f5e; box-shadow: 0 0 6px #f43f5e; }
        .prio-med { background: #f59e0b; }
        .prio-low { background: #38bdf8; }
        .t-text { flex: 1; cursor: pointer; }
        .del-btn {
            background: none;
            border: none;
            color: #64748b;
            cursor: pointer;
            font-weight: bold;
            font-size: 0.9rem;
        }
        .del-btn:hover { color: #f43f5e; }

        /* Quick Scratchpad */
        textarea#scratchpad {
            width: 100%;
            height: 75px;
            background: #05050a;
            border: 1px solid #1e1b4b;
            border-radius: 8px;
            padding: 8px 10px;
            color: #cbd5e1;
            font-family: inherit;
            font-size: 0.8rem;
            resize: none;
            user-select: text;
        }
        textarea#scratchpad:focus { outline: none; border-color: #4f46e5; }

        @media (max-width: 850px) {
            .main-grid { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>

<div class="dashboard">
    <div class="top-bar">
        <div class="brand">
            <h1>CYBERFOCUS PRO</h1>
            <span class="badge">WORKSTATION v2.0</span>
        </div>
        <div class="stats-bar">
            <div class="stat-item">
                <span class="stat-val" id="stat-sessions">0</span>
                <span class="stat-lbl">Sessions</span>
            </div>
            <div class="stat-item">
                <span class="stat-val" id="stat-minutes">0m</span>
                <span class="stat-lbl">Deep Focus</span>
            </div>
            <div class="stat-item">
                <span class="stat-val" id="stat-completed">0</span>
                <span class="stat-lbl">Tasks Done</span>
            </div>
        </div>
    </div>

    <div class="main-grid">
        <!-- Left Column: Timer + Ambient Sound Mixer -->
        <div class="panel">
            <div class="mode-tabs">
                <button class="tab active" id="tab-work" onclick="switchMode('work')">Focus</button>
                <button class="tab" id="tab-short" onclick="switchMode('short')">Short Break</button>
                <button class="tab" id="tab-long" onclick="switchMode('long')">Long Break</button>
            </div>

            <div class="ring-wrapper">
                <svg class="progress-ring" viewBox="0 0 220 220">
                    <defs>
                        <linearGradient id="cyberGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                            <stop offset="0%" stop-color="#38bdf8" />
                            <stop offset="100%" stop-color="#a855f7" />
                        </linearGradient>
                    </defs>
                    <circle class="ring-bg" cx="110" cy="110" r="96"></circle>
                    <circle class="ring-fill" id="ring-circle" cx="110" cy="110" r="96" stroke-dasharray="603.19" stroke-dashoffset="0"></circle>
                </svg>
                <div class="timer-center">
                    <div class="time-text" id="time-display">25:00</div>
                    <div class="session-label" id="mode-label">DEEP WORK</div>
                </div>
            </div>

            <div class="controls-row">
                <button class="btn primary" id="start-btn" onclick="toggleTimer()">START</button>
                <button class="btn" onclick="resetTimer()">RESET</button>
                <button class="btn" onclick="skipSession()">SKIP ⏭</button>
            </div>

            <div class="custom-time-row">
                <span>Custom Minutes:</span>
                <input type="number" id="custom-mins" min="1" max="120" value="25">
                <button class="btn" style="padding: 4px 10px; font-size: 0.72rem;" onclick="applyCustomTime()">SET</button>
            </div>
        </div>

        <!-- Right Column: Ambient Mixer + Tasks + Notes -->
        <div class="panel">
            <div class="panel-header">
                <span class="panel-title">Ambient Audio Mixer</span>
                <button class="btn" style="padding: 3px 8px; font-size: 0.68rem;" onclick="stopAllAudio()">MUTE ALL</button>
            </div>

            <div class="sound-grid">
                <div class="sound-row">
                    <span>🌧️ Cyber Rain</span>
                    <input type="range" min="0" max="1" step="0.05" value="0.4" oninput="setVolume('rain', this.value)">
                    <button class="snd-btn" id="btn-rain" onclick="toggleAudio('rain')">OFF</button>
                </div>
                <div class="sound-row">
                    <span>🌌 Deep Drone</span>
                    <input type="range" min="0" max="1" step="0.05" value="0.3" oninput="setVolume('drone', this.value)">
                    <button class="snd-btn" id="btn-drone" onclick="toggleAudio('drone')">OFF</button>
                </div>
                <div class="sound-row">
                    <span>🌊 Brown Noise</span>
                    <input type="range" min="0" max="1" step="0.05" value="0.35" oninput="setVolume('brown', this.value)">
                    <button class="snd-btn" id="btn-brown" onclick="toggleAudio('brown')">OFF</button>
                </div>
            </div>

            <div class="panel-header">
                <span class="panel-title">Mission Objectives</span>
                <button class="btn" style="padding: 3px 8px; font-size: 0.68rem;" onclick="clearCompleted()">CLEAR DONE</button>
            </div>

            <div class="task-form">
                <input type="text" id="task-input" placeholder="Enter new objective..." onkeypress="if(event.key==='Enter')addTask()">
                <select id="task-prio">
                    <option value="high">High</option>
                    <option value="med" selected>Med</option>
                    <option value="low">Low</option>
                </select>
                <button class="btn primary" style="padding: 6px 12px;" onclick="addTask()">+</button>
            </div>

            <div class="task-list" id="task-list"></div>

            <div class="panel-header" style="margin-bottom: 6px;">
                <span class="panel-title">Quick Scratchpad (Auto-Saved)</span>
            </div>
            <textarea id="scratchpad" placeholder="Jot down quick ideas, links, or reminders..." oninput="saveScratchpad()"></textarea>
        </div>
    </div>
</div>

<script>
    // --- Persistent Storage State ---
    const STORAGE_KEY = 'cyberfocus_pro_v2';
    let appData = JSON.parse(localStorage.getItem(STORAGE_KEY)) || {
        sessions: 0,
        focusMinutes: 0,
        tasks: [
            { text: "Complete primary coding milestone", prio: "high", done: false },
            { text: "Review notes & clear inbox", prio: "med", done: true }
        ],
        scratchpad: ""
    };

    function saveData() {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(appData));
        updateStatsUI();
    }

    function updateStatsUI() {
        document.getElementById('stat-sessions').innerText = appData.sessions;
        document.getElementById('stat-minutes').innerText = `${appData.focusMinutes}m`;
        const doneCount = appData.tasks.filter(t => t.done).length;
        document.getElementById('stat-completed').innerText = doneCount;
    }

    // --- Timer Engine ---
    const CIRCUMFERENCE = 2 * Math.PI * 96; // 603.19
    const modes = {
        work:  { mins: 25, label: "DEEP WORK" },
        short: { mins: 5,  label: "SHORT BREAK" },
        long:  { mins: 15, label: "LONG BREAK" }
    };

    let currentMode = 'work';
    let totalSeconds = 25 * 60;
    let remainingSeconds = 25 * 60;
    let timerId = null;
    let isRunning = false;

    function updateTimerUI() {
        const m = Math.floor(remainingSeconds / 60).toString().padStart(2, '0');
        const s = (remainingSeconds % 60).toString().padStart(2, '0');
        document.getElementById('time-display').innerText = `${m}:${s}`;
        document.title = `${m}:${s} | CyberFocus Pro`;

        const progress = remainingSeconds / totalSeconds;
        const offset = CIRCUMFERENCE * (1 - progress);
        document.getElementById('ring-circle').style.strokeDashoffset = offset;
    }

    function switchMode(mode) {
        clearInterval(timerId);
        isRunning = false;
        currentMode = mode;
        totalSeconds = modes[mode].mins * 60;
        remainingSeconds = totalSeconds;
        document.getElementById('custom-mins').value = modes[mode].mins;
        document.getElementById('mode-label').innerText = modes[mode].label;
        document.getElementById('start-btn').innerText = "START";

        document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
        document.getElementById(`tab-${mode}`).classList.add('active');
        updateTimerUI();
    }

    function applyCustomTime() {
        const val = parseInt(document.getElementById('custom-mins').value);
        if (val && val >= 1 && val <= 180) {
            clearInterval(timerId);
            isRunning = false;
            document.getElementById('start-btn').innerText = "START";
            totalSeconds = val * 60;
            remainingSeconds = totalSeconds;
            updateTimerUI();
        }
    }

    function playChime() {
        initAudio();
        const now = audioCtx.currentTime;
        [523.25, 659.25, 783.99].forEach((freq, idx) => {
            const osc = audioCtx.createOscillator();
            const gain = audioCtx.createGain();
            osc.type = 'sine';
            osc.frequency.setValueAtTime(freq, now + idx * 0.14);
            gain.gain.setValueAtTime(0.18, now + idx * 0.14);
            gain.gain.exponentialRampToValueAtTime(0.001, now + idx * 0.14 + 0.5);
            osc.connect(gain);
            gain.connect(audioCtx.destination);
            osc.start(now + idx * 0.14);
            osc.stop(now + idx * 0.14 + 0.5);
        });
    }

    function completeSession() {
        clearInterval(timerId);
        isRunning = false;
        document.getElementById('start-btn').innerText = "START";
        playChime();

        if (currentMode === 'work') {
            appData.sessions += 1;
            appData.focusMinutes += Math.round(totalSeconds / 60);
            saveData();
            switchMode(appData.sessions % 4 === 0 ? 'long' : 'short');
        } else {
            switchMode('work');
        }
    }

    function toggleTimer() {
        initAudio();
        const btn = document.getElementById('start-btn');
        if (isRunning) {
            clearInterval(timerId);
            isRunning = false;
            btn.innerText = "RESUME";
        } else {
            isRunning = true;
            btn.innerText = "PAUSE";
            timerId = setInterval(() => {
                if (remainingSeconds > 0) {
                    remainingSeconds--;
                    updateTimerUI();
                } else {
                    completeSession();
                }
            }, 1000);
        }
    }

    function resetTimer() {
        clearInterval(timerId);
        isRunning = false;
        remainingSeconds = totalSeconds;
        document.getElementById('start-btn').innerText = "START";
        updateTimerUI();
    }

    function skipSession() {
        completeSession();
    }

    // --- Multi-Channel Web Audio Ambient Engine ---
    let audioCtx = null;
    const channels = {
        rain:  { active: false, node: null, gain: null, vol: 0.4 },
        drone: { active: false, node: null, gain: null, vol: 0.3 },
        brown: { active: false, node: null, gain: null, vol: 0.35 }
    };

    function initAudio() {
        if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
        if (audioCtx.state === 'suspended') audioCtx.resume();
    }

    function toggleAudio(type) {
        initAudio();
        const ch = channels[type];
        const btn = document.getElementById(`btn-${type}`);

        if (ch.active) {
            if (ch.node) { try { ch.node.stop(); } catch(e){} }
            ch.node = null;
            ch.gain = null;
            ch.active = false;
            btn.innerText = "OFF";
            btn.classList.remove('on');
        } else {
            const gain = audioCtx.createGain();
            gain.gain.setValueAtTime(ch.vol * 0.35, audioCtx.currentTime);
            gain.connect(audioCtx.destination);

            if (type === 'rain') {
                const buf = audioCtx.createBuffer(1, audioCtx.sampleRate * 2, audioCtx.sampleRate);
                const data = buf.getChannelData(0);
                for (let i = 0; i < data.length; i++) data[i] = Math.random() * 2 - 1;
                const src = audioCtx.createBufferSource();
                src.buffer = buf;
                src.loop = true;
                const filter = audioCtx.createBiquadFilter();
                filter.type = 'bandpass';
                filter.frequency.value = 1100;
                src.connect(filter);
                filter.connect(gain);
                src.start();
                ch.node = src;
            } else if (type === 'drone') {
                const osc = audioCtx.createOscillator();
                osc.type = 'sawtooth';
                osc.frequency.setValueAtTime(55, audioCtx.currentTime);
                const filter = audioCtx.createBiquadFilter();
                filter.type = 'lowpass';
                filter.frequency.value = 160;
                osc.connect(filter);
                filter.connect(gain);
                osc.start();
                ch.node = osc;
            } else if (type === 'brown') {
                const buf = audioCtx.createBuffer(1, audioCtx.sampleRate * 2, audioCtx.sampleRate);
                const data = buf.getChannelData(0);
                let lastOut = 0.0;
                for (let i = 0; i < data.length; i++) {
                    const white = Math.random() * 2 - 1;
                    data[i] = (lastOut + (0.02 * white)) / 1.02;
                    lastOut = data[i];
                    data[i] *= 3.5;
                }
                const src = audioCtx.createBufferSource();
                src.buffer = buf;
                src.loop = true;
                src.connect(gain);
                src.start();
                ch.node = src;
            }

            ch.gain = gain;
            ch.active = true;
            btn.innerText = "ON";
            btn.classList.add('on');
        }
    }

    function setVolume(type, val) {
        const ch = channels[type];
        ch.vol = parseFloat(val);
        if (ch.gain && audioCtx) {
            ch.gain.gain.setValueAtTime(ch.vol * 0.35, audioCtx.currentTime);
        }
    }

    function stopAllAudio() {
        Object.keys(channels).forEach(k => {
            if (channels[k].active) toggleAudio(k);
        });
    }

    // --- Task & Scratchpad Logic ---
    function renderTasks() {
        const list = document.getElementById('task-list');
        list.innerHTML = '';
        appData.tasks.forEach((task, idx) => {
            const item = document.createElement('div');
            item.className = `task-item ${task.done ? 'done' : ''}`;
            item.innerHTML = `
                <span class="prio-dot prio-${task.prio}"></span>
                <span class="t-text" onclick="toggleTask(${idx})">${task.text}</span>
                <button class="del-btn" onclick="deleteTask(${idx})">×</button>
            `;
            list.appendChild(item);
        });
        updateStatsUI();
    }

    function addTask() {
        const input = document.getElementById('task-input');
        const prio = document.getElementById('task-prio').value;
        if (!input.value.trim()) return;
        appData.tasks.unshift({ text: input.value.trim(), prio: prio, done: false });
        input.value = '';
        saveData();
        renderTasks();
    }

    function toggleTask(idx) {
        appData.tasks[idx].done = !appData.tasks[idx].done;
        saveData();
        renderTasks();
    }

    function deleteTask(idx) {
        appData.tasks.splice(idx, 1);
        saveData();
        renderTasks();
    }

    function clearCompleted() {
        appData.tasks = appData.tasks.filter(t => !t.done);
        saveData();
        renderTasks();
    }

    function saveScratchpad() {
        appData.scratchpad = document.getElementById('scratchpad').value;
        saveData();
    }

    // Initialize UI
    document.getElementById('scratchpad').value = appData.scratchpad || '';
    renderTasks();
    updateTimerUI();
</script>
</body>
</html>
"""

st.components.v1.html(app_html, height=760, scrolling=False)
