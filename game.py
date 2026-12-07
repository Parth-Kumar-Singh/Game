import streamlit as st

st.set_page_config(
    page_title="SHADOW NINJA: TACTICAL | Stealth Game",
    layout="wide",
    initial_sidebar_state="collapsed"
)

hide_streamlit_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    body {background-color: #090d16;}
    </style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

game_html = r"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Shadow Ninja: Tactical</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            background-color: #090d16;
            color: #e2e8f0;
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            height: 100vh;
            overflow: hidden;
            user-select: none;
        }
        #top-bar {
            display: flex;
            justify-content: space-between;
            align-items: center;
            width: 720px;
            margin-bottom: 12px;
            padding: 12px 20px;
            background: rgba(15, 23, 42, 0.9);
            border: 1px solid #1e293b;
            border-radius: 10px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.4);
        }
        .hud-group { display: flex; gap: 20px; align-items: center; }
        .stat-label { font-size: 0.75rem; color: #64748b; text-transform: uppercase; letter-spacing: 1px; }
        .stat-val { font-size: 1.1rem; font-weight: 800; color: #38bdf8; }
        #game-wrapper {
            position: relative;
            border-radius: 12px;
            overflow: hidden;
            border: 2px solid #1e293b;
            box-shadow: 0 25px 60px rgba(0, 0, 0, 0.75);
        }
        canvas { display: block; background-color: #0f172a; cursor: crosshair; }
        #overlay {
            position: absolute;
            top: 0; left: 0; width: 100%; height: 100%;
            background: rgba(9, 13, 22, 0.94);
            backdrop-filter: blur(6px);
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
            padding: 32px;
            z-index: 20;
        }
        h1 {
            font-size: 2.8rem;
            font-weight: 900;
            letter-spacing: 3px;
            margin-bottom: 8px;
            background: linear-gradient(135deg, #38bdf8 0%, #818cf8 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .subtitle { color: #94a3b8; font-size: 1rem; max-width: 500px; line-height: 1.6; margin-bottom: 24px; }
        .mechanics-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 12px;
            text-align: left;
            background: rgba(30, 41, 59, 0.5);
            padding: 16px;
            border-radius: 10px;
            border: 1px solid #334155;
            margin-bottom: 28px;
            width: 100%;
            max-width: 540px;
            font-size: 0.85rem;
        }
        .mech-item b { color: #38bdf8; }
        .btn {
            background: linear-gradient(135deg, #0284c7, #2563eb);
            color: white;
            border: none;
            padding: 14px 40px;
            font-size: 1.05rem;
            font-weight: 700;
            letter-spacing: 1px;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.2s;
            box-shadow: 0 4px 15px rgba(37, 99, 235, 0.4);
        }
        .btn:hover { transform: translateY(-2px); box-shadow: 0 6px 20px rgba(37, 99, 235, 0.6); }
        #footer-bar {
            width: 720px;
            margin-top: 10px;
            display: flex;
            justify-content: space-between;
            font-size: 0.82rem;
            color: #64748b;
        }
    </style>
</head>
<body>

    <div id="top-bar">
        <div class="hud-group">
            <div><div class="stat-label">Sector</div><div class="stat-val" id="ui-level">1 / 4</div></div>
            <div><div class="stat-label">Turns</div><div class="stat-val" id="ui-turns">0</div></div>
            <div><div class="stat-label">Kunai</div><div class="stat-val" id="ui-kunai" style="color:#f59e0b;">3</div></div>
            <div><div class="stat-label">Dash</div><div class="stat-val" id="ui-dash" style="color:#10b981;">READY</div></div>
        </div>
        <div style="text-align:right;">
            <div class="stat-label">Stealth Status</div>
            <div class="stat-val" id="ui-status" style="color:#10b981;">UNDETECTED</div>
        </div>
    </div>

    <div id="game-wrapper">
        <canvas id="gameCanvas" width="720" height="600"></canvas>
        <div id="overlay">
            <h1 id="ov-title">SHADOW NINJA</h1>
            <p class="subtitle" id="ov-desc">Infiltrate heavily guarded cyber-facilities. Outsmart patrolling guards, hack laser grids, and vanish into the shadows.</p>
            <div class="mechanics-grid">
                <div class="mech-item"><b>WASD / Arrows:</b> Move 1 Tile</div>
                <div class="mech-item"><b>Shift + Move:</b> Shadow Dash (2 Tiles)</div>
                <div class="mech-item"><b>Left-Click Floor:</b> Throw Distraction Kunai</div>
                <div class="mech-item"><b>Spacebar:</b> Wait / Hold Position</div>
                <div class="mech-item"><b>Backstab Guard:</b> Walk into guard from behind</div>
                <div class="mech-item"><b>Purple Smoke:</b> 100% Invisible Cover</div>
            </div>
            <button class="btn" id="ov-btn" onclick="startGame()">INITIATE INFILTRATION</button>
        </div>
    </div>

    <div id="footer-bar">
        <span>Tip: Click a tile near a guard to lure them away from their post.</span>
        <span id="ui-lasers">LASERS: ACTIVE (Cycle: 2 Turns)</span>
    </div>

    <script>
        const canvas = document.getElementById('gameCanvas');
        const ctx = canvas.getContext('2d');
        const COLS = 12;
        const ROWS = 10;
        const TILE = 60;

        let audioCtx = null;
        function playTone(freq, type, duration, vol=0.1) {
            try {
                if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
                if (audioCtx.state === 'suspended') audioCtx.resume();
                const osc = audioCtx.createOscillator();
                const gain = audioCtx.createGain();
                osc.type = type;
                osc.frequency.setValueAtTime(freq, audioCtx.currentTime);
                gain.gain.setValueAtTime(vol, audioCtx.currentTime);
                gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + duration);
                osc.connect(gain);
                gain.connect(audioCtx.destination);
                osc.start();
                osc.stop(audioCtx.currentTime + duration);
            } catch(e) {
                // Audio context blocked until user interaction
            }
        }

        const levels = [
            {
                map: [
                    [1,1,1,1,1,1,1,1,1,1,1,1],
                    [1,0,0,0,1,0,0,0,0,0,0,1],
                    [1,0,1,0,1,0,1,1,'S',1,0,1],
                    [1,0,1,0,0,0,0,1,0,1,0,1],
                    [1,0,1,1,1,'L',1,1,0,0,0,1],
                    [1,0,0,'S',0,0,0,0,0,1,0,1],
                    [1,1,1,0,1,1,1,0,1,1,0,1],
                    [1,'T',0,0,0,0,1,0,0,0,0,1],
                    [1,0,1,1,1,0,0,0,1,0,'E',1],
                    [1,1,1,1,1,1,1,1,1,1,1,1]
                ],
                start: { x: 1, y: 1 },
                guards: [
                    { path: [{x:5,y:1},{x:6,y:1},{x:7,y:1},{x:8,y:1},{x:9,y:1},{x:8,y:1},{x:7,y:1},{x:6,y:1}], dir: 'DOWN' },
                    { path: [{x:3,y:5},{x:4,y:5},{x:5,y:5},{x:6,y:5},{x:5,y:5},{x:4,y:5}], dir: 'UP' },
                    { path: [{x:10,y:4},{x:10,y:5},{x:10,y:6},{x:10,y:7},{x:10,y:6},{x:10,y:5}], dir: 'LEFT' }
                ]
            },
            {
                map: [
                    [1,1,1,1,1,1,1,1,1,1,1,1],
                    [1,0,0,0,0,0,1,0,0,0,'T',1],
                    [1,0,1,1,1,0,1,0,1,1,0,1],
                    [1,0,1,'S',0,0,0,0,0,1,0,1],
                    [1,0,1,0,1,1,'L',1,0,0,0,1],
                    [1,0,0,0,1,'S',0,1,1,1,0,1],
                    [1,1,1,0,1,0,0,0,0,0,0,1],
                    [1,0,0,0,0,0,1,'L',1,1,0,1],
                    [1,0,1,1,1,0,1,0,0,0,'E',1],
                    [1,1,1,1,1,1,1,1,1,1,1,1]
                ],
                start: { x: 1, y: 1 },
                guards: [
                    { path: [{x:5,y:1},{x:5,y:2},{x:5,y:3},{x:4,y:3},{x:5,y:3},{x:5,y:2}], dir: 'LEFT' },
                    { path: [{x:8,y:3},{x:8,y:4},{x:8,y:5},{x:8,y:6},{x:8,y:5},{x:8,y:4}], dir: 'LEFT' },
                    { path: [{x:2,y:7},{x:3,y:7},{x:4,y:7},{x:5,y:7},{x:4,y:7},{x:3,y:7}], dir: 'UP' },
                    { path: [{x:10,y:5},{x:10,y:6},{x:10,y:7},{x:10,y:6}], dir: 'LEFT' }
                ]
            },
            {
                map: [
                    [1,1,1,1,1,1,1,1,1,1,1,1],
                    [1,0,0,1,0,0,0,0,0,0,0,1],
                    [1,0,0,1,0,1,1,'S',1,1,0,1],
                    [1,0,0,0,0,1,'T',0,0,1,0,1],
                    [1,1,'L',1,0,1,1,1,0,1,0,1],
                    [1,0,0,0,0,0,0,0,0,0,0,1],
                    [1,0,1,1,1,'L',1,1,1,0,1,1],
                    [1,0,1,'S',0,0,0,'S',1,0,0,1],
                    [1,0,0,0,1,0,0,0,1,0,'E',1],
                    [1,1,1,1,1,1,1,1,1,1,1,1]
                ],
                start: { x: 1, y: 1 },
                guards: [
                    { path: [{x:4,y:1},{x:5,y:1},{x:6,y:1},{x:7,y:1},{x:8,y:1},{x:7,y:1},{x:6,y:1},{x:5,y:1}], dir: 'DOWN' },
                    { path: [{x:2,y:5},{x:3,y:5},{x:4,y:5},{x:5,y:5},{x:6,y:5},{x:7,y:5},{x:6,y:5},{x:5,y:5},{x:4,y:5},{x:3,y:5}], dir: 'UP' },
                    { path: [{x:10,y:2},{x:10,y:3},{x:10,y:4},{x:10,y:5},{x:10,y:4},{x:10,y:3}], dir: 'LEFT' },
                    { path: [{x:5,y:8},{x:6,y:8},{x:7,y:8},{x:6,y:8}], dir: 'UP' }
                ]
            },
            {
                map: [
                    [1,1,1,1,1,1,1,1,1,1,1,1],
                    [1,0,0,0,0,0,0,0,0,0,'T',1],
                    [1,0,1,1,'L',1,1,1,'L',1,0,1],
                    [1,0,1,'S',0,0,0,0,0,1,0,1],
                    [1,0,0,0,1,1,'S',1,0,0,0,1],
                    [1,1,1,0,1,0,0,1,0,1,1,1],
                    [1,0,0,0,0,0,0,0,0,0,0,1],
                    [1,0,1,1,1,'L',1,1,1,1,0,1],
                    [1,0,0,'S',0,0,0,0,0,0,'E',1],
                    [1,1,1,1,1,1,1,1,1,1,1,1]
                ],
                start: { x: 1, y: 1 },
                guards: [
                    { path: [{x:3,y:1},{x:4,y:1},{x:5,y:1},{x:6,y:1},{x:7,y:1},{x:8,y:1},{x:7,y:1},{x:6,y:1},{x:5,y:1},{x:4,y:1}], dir: 'DOWN' },
                    { path: [{x:3,y:3},{x:4,y:3},{x:5,y:3},{x:6,y:3},{x:7,y:3},{x:6,y:3},{x:5,y:3},{x:4,y:3}], dir: 'DOWN' },
                    { path: [{x:2,y:6},{x:3,y:6},{x:4,y:6},{x:5,y:6},{x:6,y:6},{x:7,y:6},{x:8,y:6},{x:7,y:6},{x:6,y:6},{x:5,y:6},{x:4,y:6},{x:3,y:6}], dir: 'UP' },
                    { path: [{x:4,y:8},{x:5,y:8},{x:6,y:8},{x:7,y:8},{x:8,y:8},{x:7,y:8},{x:6,y:8},{x:5,y:8}], dir: 'UP' }
                ]
            }
        ];

        let state = {
            levelIdx: 0,
            turns: 0,
            kunai: 3,
            dashCooldown: 0,
            lasersDisabled: false,
            active: false,
            map: [],
            player: { x: 1, y: 1, visX: 1, visY: 1 },
            guards: [],
            particles: [],
            noisePing: null
        };

        function spawnParticles(gx, gy, color, count=12) {
            for (let i = 0; i < count; i++) {
                state.particles.push({
                    x: gx * TILE + TILE / 2,
                    y: gy * TILE + TILE / 2,
                    vx: (Math.random() - 0.5) * 6,
                    vy: (Math.random() - 0.5) * 6,
                    life: 1.0,
                    color: color
                });
            }
        }

        function loadLevel(idx) {
            const blueprint = levels[idx];
            state.levelIdx = idx;
            state.map = blueprint.map.map(row => [...row]);
            state.player = { x: blueprint.start.x, y: blueprint.start.y, visX: blueprint.start.x, visY: blueprint.start.y };
            state.kunai = 3;
            state.dashCooldown = 0;
            state.lasersDisabled = false;
            state.noisePing = null;
            state.guards = blueprint.guards.map(g => ({
                path: g.path,
                step: 0,
                x: g.path[0].x,
                y: g.path[0].y,
                visX: g.path[0].x,
                visY: g.path[0].y,
                dir: g.dir,
                alertTimer: 0,
                target: null,
                alive: true
            }));
            updateHUD();
        }

        function startGame() {
            document.getElementById('overlay').style.display = 'none';
            state.turns = 0;
            state.active = true;
            playTone(440, 'sine', 0.15);
            loadLevel(0);
        }

        function endGame(title, desc, btnText, isWin=false) {
            state.active = false;
            playTone(isWin ? 660 : 150, isWin ? 'triangle' : 'sawtooth', 0.4, 0.15);
            document.getElementById('ov-title').innerText = title;
            document.getElementById('ov-desc').innerText = desc;
            document.getElementById('ov-btn').innerText = btnText;
            document.getElementById('overlay').style.display = 'flex';
        }

        function updateHUD() {
            document.getElementById('ui-level').innerText = `${state.levelIdx + 1} / ${levels.length}`;
            document.getElementById('ui-turns').innerText = state.turns;
            document.getElementById('ui-kunai').innerText = state.kunai;
            
            const dashEl = document.getElementById('ui-dash');
            if (state.dashCooldown === 0) {
                dashEl.innerText = "READY";
                dashEl.style.color = "#10b981";
            } else {
                dashEl.innerText = `${state.dashCooldown}T`;
                dashEl.style.color = "#64748b";
            }

            const lasersOn = !state.lasersDisabled && (state.turns % 4 < 2);
            const laserEl = document.getElementById('ui-lasers');
            if (state.lasersDisabled) {
                laserEl.innerText = "LASERS: HACKED & OFFLINE";
                laserEl.style.color = "#38bdf8";
            } else {
                laserEl.innerText = lasersOn ? "LASERS: ACTIVE (DANGER)" : "LASERS: CYCLING OFF";
                laserEl.style.color = lasersOn ? "#ef4444" : "#10b981";
            }

            const inSmoke = state.map[state.player.y][state.player.x] === 'S';
            const statusEl = document.getElementById('ui-status');
            if (inSmoke) {
                statusEl.innerText = "HIDDEN IN SMOKE";
                statusEl.style.color = "#a855f7";
            } else if (state.guards.some(g => g.alive && g.alertTimer > 0)) {
                statusEl.innerText = "GUARD INVESTIGATING";
                statusEl.style.color = "#f59e0b";
            } else {
                statusEl.innerText = "UNDETECTED";
                statusEl.style.color = "#10b981";
            }
        }

        function getGuardVision(g) {
            if (!g.alive) return [];
            let tiles = [];
            const dirs = {
                'UP':    { dx: 0, dy: -1, px: 1, py: 0 },
                'DOWN':  { dx: 0, dy: 1,  px: 1, py: 0 },
                'LEFT':  { dx: -1, dy: 0, px: 0, py: 1 },
                'RIGHT': { dx: 1, dy: 0,  px: 0, py: 1 }
            };
            const d = dirs[g.dir];

            for (let dist = 1; dist <= 3; dist++) {
                let cx = g.x + d.dx * dist;
                let cy = g.y + d.dy * dist;
                if (cy < 0 || cy >= ROWS || cx < 0 || cx >= COLS || state.map[cy][cx] === 1) break;
                tiles.push({ x: cx, y: cy });

                if (dist >= 2) {
                    [-1, 1].forEach(side => {
                        let sx = cx + d.px * side;
                        let sy = cy + d.py * side;
                        if (sy >= 0 && sy < ROWS && sx >= 0 && sx < COLS && state.map[sy][sx] !== 1) {
                            tiles.push({ x: sx, y: sy });
                        }
                    });
                }
            }
            return tiles;
        }

        function advanceTurn() {
            state.turns++;
            if (state.dashCooldown > 0) state.dashCooldown--;

            if (state.map[state.player.y][state.player.x] === 'T' && !state.lasersDisabled) {
                state.lasersDisabled = true;
                playTone(880, 'sine', 0.25, 0.15);
                spawnParticles(state.player.x, state.player.y, '#38bdf8', 20);
            }

            const lasersOn = !state.lasersDisabled && (state.turns % 4 < 2);
            if (lasersOn && state.map[state.player.y][state.player.x] === 'L') {
                spawnParticles(state.player.x, state.player.y, '#ef4444', 25);
                endGame("LASER TRIPPED", "You walked into an active security laser grid.", "RETRY SECTOR");
                return;
            }

            for (let g of state.guards) {
                if (!g.alive) continue;

                if (g.x === state.player.x && g.y === state.player.y) {
                    g.alive = false;
                    playTone(220, 'square', 0.2, 0.15);
                    spawnParticles(g.x, g.y, '#ef4444', 25);
                    continue;
                }

                let prevX = g.x, prevY = g.y;

                if (g.alertTimer > 0 && g.target) {
                    g.alertTimer--;
                    let dx = Math.sign(g.target.x - g.x);
                    let dy = Math.sign(g.target.y - g.y);
                    if (dx !== 0 && state.map[g.y][g.x + dx] !== 1) g.x += dx;
                    else if (dy !== 0 && state.map[g.y + dy][g.x] !== 1) g.y += dy;
                    if (g.alertTimer === 0) g.target = null;
                } else {
                    g.step = (g.step + 1) % g.path.length;
                    g.x = g.path[g.step].x;
                    g.y = g.path[g.step].y;
                }

                if (g.x > prevX) g.dir = 'RIGHT';
                else if (g.x < prevX) g.dir = 'LEFT';
                else if (g.y > prevY) g.dir = 'DOWN';
                else if (g.y < prevY) g.dir = 'UP';

                if (g.x === state.player.x && g.y === state.player.y) {
                    endGame("CAPTURED", "A patrolling guard intercepted your position.", "RETRY SECTOR");
                    return;
                }

                const playerHidden = state.map[state.player.y][state.player.x] === 'S';
                if (!playerHidden) {
                    const vision = getGuardVision(g);
                    if (vision.some(t => t.x === state.player.x && t.y === state.player.y)) {
                        spawnParticles(state.player.x, state.player.y, '#facc15', 25);
                        endGame("ALARM TRIGGERED", "You were spotted inside a guard's spotlight cone.", "RETRY SECTOR");
                        return;
                    }
                }
            }

            updateHUD();

            if (state.map[state.player.y][state.player.x] === 'E') {
                playTone(523.25, 'sine', 0.15);
                setTimeout(() => playTone(659.25, 'sine', 0.25), 120);
                if (state.levelIdx + 1 < levels.length) {
                    loadLevel(state.levelIdx + 1);
                } else {
                    endGame("FACILITY INFILTRATED", `All 4 sectors cleared in ${state.turns} tactical turns!`, "PLAY AGAIN", true);
                }
            }
        }

        document.addEventListener('keydown', (e) => {
            if (!state.active) return;
            let dx = 0, dy = 0;
            if (e.code === 'ArrowUp' || e.code === 'KeyW') dy = -1;
            else if (e.code === 'ArrowDown' || e.code === 'KeyS') dy = 1;
            else if (e.code === 'ArrowLeft' || e.code === 'KeyA') dx = -1;
            else if (e.code === 'ArrowRight' || e.code === 'KeyD') dx = 1;
            else if (e.code === 'Space') {
                e.preventDefault();
                playTone(300, 'sine', 0.05, 0.05);
                advanceTurn();
                return;
            } else {
                return;
            }

            e.preventDefault();

            if (e.shiftKey && state.dashCooldown === 0) {
                let tx = state.player.x + dx * 2;
                let ty = state.player.y + dy * 2;
                let midX = state.player.x + dx;
                let midY = state.player.y + dy;
                if (ty >= 0 && ty < ROWS && tx >= 0 && tx < COLS && state.map[ty][tx] !== 1 && state.map[midY][midX] !== 1) {
                    spawnParticles(state.player.x, state.player.y, '#38bdf8', 15);
                    state.player.x = tx;
                    state.player.y = ty;
                    state.dashCooldown = 3;
                    playTone(600, 'triangle', 0.15, 0.12);
                    advanceTurn();
                    return;
                }
            }

            let nx = state.player.x + dx;
            let ny = state.player.y + dy;
            if (ny >= 0 && ny < ROWS && nx >= 0 && nx < COLS && state.map[ny][nx] !== 1) {
                state.player.x = nx;
                state.player.y = ny;
                playTone(260, 'sine', 0.06, 0.06);
                advanceTurn();
            }
        });

        canvas.addEventListener('click', (e) => {
            if (!state.active || state.kunai <= 0) return;
            const rect = canvas.getBoundingClientRect();
            const gx = Math.floor((e.clientX - rect.left) / TILE);
            const gy = Math.floor((e.clientY - rect.top) / TILE);

            if (gy >= 0 && gy < ROWS && gx >= 0 && gx < COLS && state.map[gy][gx] !== 1) {
                state.kunai--;
                state.noisePing = { x: gx, y: gy, radius: 10, alpha: 1.0 };
                playTone(950, 'sine', 0.12, 0.12);
                spawnParticles(gx, gy, '#f59e0b', 14);

                state.guards.forEach(g => {
                    if (g.alive && Math.hypot(g.x - gx, g.y - gy) <= 4.5) {
                        g.alertTimer = 3;
                        g.target = { x: gx, y: gy };
                    }
                });
                advanceTurn();
            }
        });

        function render() {
            ctx.clearRect(0, 0, canvas.width, canvas.height);

            state.player.visX += (state.player.x - state.player.visX) * 0.3;
            state.player.visY += (state.player.y - state.player.visY) * 0.3;
            state.guards.forEach(g => {
                g.visX += (g.x - g.visX) * 0.25;
                g.visY += (g.y - g.visY) * 0.25;
            });

            const lasersOn = !state.lasersDisabled && (state.turns % 4 < 2);

            for (let y = 0; y < ROWS; y++) {
                for (let x = 0; x < COLS; x++) {
                    const px = x * TILE;
                    const py = y * TILE;
                    const cell = state.map[y][x];

                    if (cell === 1) {
                        ctx.fillStyle = '#090d16';
                        ctx.fillRect(px, py, TILE, TILE);
                        ctx.strokeStyle = '#1e293b';
                        ctx.strokeRect(px + 1, py + 1, TILE - 2, TILE - 2);
                    } else {
                        ctx.fillStyle = '#111827';
                        ctx.fillRect(px, py, TILE, TILE);
                        ctx.strokeStyle = 'rgba(255,255,255,0.03)';
                        ctx.strokeRect(px, py, TILE, TILE);
                    }

                    if (cell === 'S') {
                        ctx.fillStyle = 'rgba(168, 85, 247, 0.22)';
                        ctx.fillRect(px + 4, py + 4, TILE - 8, TILE - 8);
                        ctx.strokeStyle = 'rgba(168, 85, 247, 0.5)';
                        ctx.setLineDash([4, 4]);
                        ctx.strokeRect(px + 6, py + 6, TILE - 12, TILE - 12);
                        ctx.setLineDash([]);
                    }

                    if (cell === 'L') {
                        if (lasersOn) {
                            ctx.fillStyle = 'rgba(239, 68, 68, 0.25)';
                            ctx.fillRect(px, py, TILE, TILE);
                            ctx.strokeStyle = '#ef4444';
                            ctx.lineWidth = 3;
                            ctx.beginPath();
                            ctx.moveTo(px + 6, py + TILE / 2);
                            ctx.lineTo(px + TILE - 6, py + TILE / 2);
                            ctx.stroke();
                            ctx.lineWidth = 1;
                        } else {
                            ctx.strokeStyle = 'rgba(239, 68, 68, 0.25)';
                            ctx.setLineDash([3, 5]);
                            ctx.beginPath();
                            ctx.moveTo(px + 6, py + TILE / 2);
                            ctx.lineTo(px + TILE - 6, py + TILE / 2);
                            ctx.stroke();
                            ctx.setLineDash([]);
                        }
                    }

                    if (cell === 'T') {
                        ctx.fillStyle = state.lasersDisabled ? 'rgba(100,116,139,0.2)' : 'rgba(56,189,248,0.2)';
                        ctx.fillRect(px + 10, py + 10, TILE - 20, TILE - 20);
                        ctx.strokeStyle = state.lasersDisabled ? '#64748b' : '#38bdf8';
                        ctx.lineWidth = 2;
                        ctx.strokeRect(px + 10, py + 10, TILE - 20, TILE - 20);
                        ctx.lineWidth = 1;
                    }

                    if (cell === 'E') {
                        ctx.fillStyle = 'rgba(16, 185, 129, 0.22)';
                        ctx.fillRect(px + 6, py + 6, TILE - 12, TILE - 12);
                        ctx.strokeStyle = '#10b981';
                        ctx.lineWidth = 2.5;
                        ctx.strokeRect(px + 10, py + 10, TILE - 20, TILE - 20);
                        ctx.lineWidth = 1;
                    }
                }
            }

            state.guards.forEach(g => {
                if (!g.alive) return;
                const vision = getGuardVision(g);
                vision.forEach(t => {
                    ctx.fillStyle = g.alertTimer > 0 ? 'rgba(245, 158, 11, 0.26)' : 'rgba(250, 204, 21, 0.16)';
                    ctx.fillRect(t.x * TILE, t.y * TILE, TILE, TILE);
                });
            });

            if (state.noisePing && state.noisePing.alpha > 0) {
                ctx.beginPath();
                ctx.arc(state.noisePing.x * TILE + TILE / 2, state.noisePing.y * TILE + TILE / 2, state.noisePing.radius, 0, Math.PI * 2);
                ctx.strokeStyle = `rgba(245, 158, 11, ${state.noisePing.alpha})`;
                ctx.lineWidth = 2;
                ctx.stroke();
                ctx.lineWidth = 1;
                state.noisePing.radius += 2.2;
                state.noisePing.alpha -= 0.025;
            }

            state.guards.forEach(g => {
                if (!g.alive) return;
                const gx = g.visX * TILE + TILE / 2;
                const gy = g.visY * TILE + TILE / 2;

                ctx.beginPath();
                ctx.arc(gx, gy, 17, 0, Math.PI * 2);
                ctx.fillStyle = g.alertTimer > 0 ? '#f59e0b' : '#ef4444';
                ctx.fill();
                ctx.strokeStyle = '#ffffff';
                ctx.lineWidth = 2;
                ctx.stroke();
                ctx.lineWidth = 1;

                if (g.alertTimer > 0) {
                    ctx.fillStyle = '#fef08a';
                    ctx.font = 'bold 16px sans-serif';
                    ctx.fillText('?', gx - 4, gy - 22);
                }
            });

            const plX = state.player.visX * TILE + TILE / 2;
            const plY = state.player.visY * TILE + TILE / 2;
            const inSmoke = state.map[state.player.y][state.player.x] === 'S';

            ctx.save();
            if (inSmoke) ctx.globalAlpha = 0.45;
            ctx.beginPath();
            ctx.arc(plX, plY, 17, 0, Math.PI * 2);
            ctx.fillStyle = '#38bdf8';
            ctx.fill();
            ctx.strokeStyle = '#ffffff';
            ctx.lineWidth = 2.5;
            ctx.stroke();
            ctx.restore();

            for (let i = state.particles.length - 1; i >= 0; i--) {
                let p = state.particles[i];
                p.x += p.vx;
                p.y += p.vy;
                p.life -= 0.04;
                if (p.life <= 0) {
                    state.particles.splice(i, 1);
                } else {
                    ctx.globalAlpha = p.life;
                    ctx.fillStyle = p.color;
                    ctx.fillRect(p.x - 2, p.y - 2, 4, 4);
                    ctx.globalAlpha = 1.0;
                }
            }

            requestAnimationFrame(render);
        }

        render();
    </script>
</body>
</html>
"""

st.components.v1.html(game_html, height=740, scrolling=False)
