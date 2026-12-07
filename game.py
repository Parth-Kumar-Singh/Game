import streamlit as st

st.set_page_config(
    page_title="SHADOW NINJA | Stealth Puzzle",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Hide Streamlit default UI elements
hide_streamlit_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    </style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

game_html = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Shadow Ninja - Stealth Puzzle</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            background-color: #0f172a;
            color: #f8fafc;
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            height: 100vh;
            overflow: hidden;
            user-select: none;
        }
        #header {
            display: flex;
            justify-content: space-between;
            width: 600px;
            margin-bottom: 16px;
            padding: 12px 20px;
            background: rgba(30, 41, 59, 0.8);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 12px;
        }
        .stat { font-weight: 700; font-size: 1rem; color: #38bdf8; }
        #game-container {
            position: relative;
            box-shadow: 0 20px 50px rgba(0, 0, 0, 0.6);
            border-radius: 12px;
            overflow: hidden;
            border: 2px solid #334155;
        }
        canvas {
            display: block;
            background-color: #1e293b;
        }
        #overlay {
            position: absolute;
            top: 0; left: 0; width: 100%; height: 100%;
            background: rgba(15, 23, 42, 0.92);
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
            padding: 20px;
            z-index: 10;
        }
        h1 {
            font-size: 2.8rem;
            font-weight: 800;
            letter-spacing: 2px;
            margin-bottom: 10px;
            background: linear-gradient(to right, #38bdf8, #818cf8);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        p { color: #94a3b8; max-width: 420px; line-height: 1.5; margin-bottom: 24px; }
        .btn {
            background: #38bdf8;
            color: #0f172a;
            border: none;
            padding: 12px 32px;
            font-size: 1.05rem;
            font-weight: 700;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.2s;
        }
        .btn:hover { background: #0ea5e9; transform: translateY(-2px); }
        #controls-hint {
            margin-top: 14px;
            color: #64748b;
            font-size: 0.9rem;
        }
    </style>
</head>
<body>

    <div id="header">
        <div>LEVEL: <span id="level-display" class="stat">1 / 3</span></div>
        <div>MOVES: <span id="moves-display" class="stat">0</span></div>
        <div>STATUS: <span id="status-display" class="stat" style="color: #10b981;">HIDDEN</span></div>
    </div>

    <div id="game-container">
        <canvas id="gameCanvas" width="600" height="600"></canvas>
        
        <div id="overlay">
            <h1 id="overlay-title">SHADOW NINJA</h1>
            <p id="overlay-desc">Infiltrate the facility undetected. Guards move every time you move. Stay out of their yellow spotlight cones and reach the green extraction terminal.</p>
            <button class="btn" id="start-btn" onclick="startGame()">START MISSION</button>
        </div>
    </div>

    <div id="controls-hint">Controls: <b>WASD / Arrow Keys</b> to Move | <b>Spacebar</b> to Wait 1 Turn</div>

    <script>
        const canvas = document.getElementById('gameCanvas');
        const ctx = canvas.getContext('2d');
        const GRID_SIZE = 10;
        const TILE_SIZE = canvas.width / GRID_SIZE;

        let currentLevel = 0;
        let moves = 0;
        let gameActive = false;

        // Player state
        let player = { x: 1, y: 1 };

        // Level Definitions (1 = Wall, 0 = Floor, E = Exit)
        const levels = [
            {
                map: [
                    [1,1,1,1,1,1,1,1,1,1],
                    [1,0,0,0,1,0,0,0,0,1],
                    [1,0,1,0,1,0,1,1,0,1],
                    [1,0,1,0,0,0,0,0,0,1],
                    [1,0,1,1,1,0,1,1,0,1],
                    [1,0,0,0,0,0,1,0,0,1],
                    [1,1,1,0,1,0,1,0,1,1],
                    [1,0,0,0,1,0,0,0,0,1],
                    [1,0,1,0,0,0,1,0,'E',1],
                    [1,1,1,1,1,1,1,1,1,1]
                ],
                start: { x: 1, y: 1 },
                guards: [
                    { path: [{x:5,y:1},{x:6,y:1},{x:7,y:1},{x:8,y:1},{x:7,y:1},{x:6,y:1}], step: 0, dir: 'DOWN' },
                    { path: [{x:3,y:5},{x:4,y:5},{x:5,y:5},{x:4,y:5}], step: 0, dir: 'LEFT' }
                ]
            },
            {
                map: [
                    [1,1,1,1,1,1,1,1,1,1],
                    [1,0,0,0,0,0,0,0,0,1],
                    [1,0,1,1,0,1,1,1,0,1],
                    [1,0,1,0,0,0,0,1,0,1],
                    [1,0,0,0,1,1,0,0,0,1],
                    [1,1,1,0,1,1,0,1,1,1],
                    [1,0,0,0,0,0,0,0,0,1],
                    [1,0,1,1,1,0,1,1,0,1],
                    [1,0,0,0,0,0,1,'E',0,1],
                    [1,1,1,1,1,1,1,1,1,1]
                ],
                start: { x: 1, y: 1 },
                guards: [
                    { path: [{x:4,y:1},{x:5,y:1},{x:6,y:1},{x:7,y:1},{x:6,y:1},{x:5,y:1}], step: 0, dir: 'DOWN' },
                    { path: [{x:8,y:4},{x:7,y:4},{x:6,y:4},{x:7,y:4}], step: 0, dir: 'LEFT' },
                    { path: [{x:2,y:6},{x:3,y:6},{x:4,y:6},{x:5,y:6},{x:4,y:6},{x:3,y:6}], step: 0, dir: 'UP' }
                ]
            },
            {
                map: [
                    [1,1,1,1,1,1,1,1,1,1],
                    [1,0,0,1,0,0,0,0,0,1],
                    [1,0,0,1,0,1,1,1,0,1],
                    [1,0,0,0,0,0,0,1,0,1],
                    [1,1,1,0,1,1,0,0,0,1],
                    [1,0,0,0,1,0,0,1,0,1],
                    [1,0,1,0,0,0,1,1,0,1],
                    [1,0,1,1,1,0,0,0,0,1],
                    [1,0,0,0,0,0,1,0,'E',1],
                    [1,1,1,1,1,1,1,1,1,1]
                ],
                start: { x: 1, y: 1 },
                guards: [
                    { path: [{x:4,y:1},{x:5,y:1},{x:6,y:1},{x:7,y:1},{x:8,y:1},{x:7,y:1},{x:6,y:1},{x:5,y:1}], step: 0, dir: 'DOWN' },
                    { path: [{x:3,y:3},{x:4,y:3},{x:5,y:3},{x:6,y:3},{x:5,y:3},{x:4,y:3}], step: 0, dir: 'DOWN' },
                    { path: [{x:8,y:5},{x:8,y:6},{x:8,y:7},{x:8,y:6}], step: 0, dir: 'LEFT' },
                    { path: [{x:1,y:8},{x:2,y:8},{x:3,y:8},{x:4,y:8},{x:3,y:8},{x:2,y:8}], step: 0, dir: 'UP' }
                ]
            }
        ];

        let activeGuards = [];

        function loadLevel(lvlIndex) {
            const lvl = levels[lvlIndex];
            player = { ...lvl.start };
            activeGuards = lvl.guards.map(g => ({
                path: g.path,
                step: 0,
                x: g.path[0].x,
                y: g.path[0].y,
                dir: g.dir
            }));
            document.getElementById('level-display').innerText = `${lvlIndex + 1} / ${levels.length}`;
            document.getElementById('status-display').innerText = "HIDDEN";
            document.getElementById('status-display').style.color = "#10b981";
            draw();
        }

        function startGame() {
            document.getElementById('overlay').style.display = 'none';
            currentLevel = 0;
            moves = 0;
            document.getElementById('moves-display').innerText = moves;
            gameActive = true;
            loadLevel(currentLevel);
        }

        function triggerGameOver(title, desc, btnText) {
            gameActive = false;
            document.getElementById('overlay-title').innerText = title;
            document.getElementById('overlay-desc').innerText = desc;
            document.getElementById('start-btn').innerText = btnText;
            document.getElementById('overlay').style.display = 'flex';
        }

        function getVisionTiles(guard) {
            const map = levels[currentLevel].map;
            let tiles = [];
            let dx = 0, dy = 0;
            if (guard.dir === 'UP') dy = -1;
            if (guard.dir === 'DOWN') dy = 1;
            if (guard.dir === 'LEFT') dx = -1;
            if (guard.dir === 'RIGHT') dx = 1;

            // Vision extends up to 3 tiles forward unless blocked by a wall
            for (let i = 1; i <= 3; i++) {
                let tx = guard.x + dx * i;
                let ty = guard.y + dy * i;
                if (ty >= 0 && ty < GRID_SIZE && tx >= 0 && tx < GRID_SIZE) {
                    if (map[ty][tx] === 1) break; // Wall blocks sight
                    tiles.push({ x: tx, y: ty });
                }
            }
            return tiles;
        }

        function updateTurn() {
            moves++;
            document.getElementById('moves-display').innerText = moves;
            const map = levels[currentLevel].map;

            // Move Guards
            activeGuards.forEach(g => {
                let prevX = g.x;
                let prevY = g.y;
                g.step = (g.step + 1) % g.path.length;
                g.x = g.path[g.step].x;
                g.y = g.path[g.step].y;

                // Update facing direction based on movement
                if (g.x > prevX) g.dir = 'RIGHT';
                else if (g.x < prevX) g.dir = 'LEFT';
                else if (g.y > prevY) g.dir = 'DOWN';
                else if (g.y < prevY) g.dir = 'UP';
            });

            draw();

            // Check Detection
            for (let g of activeGuards) {
                if (g.x === player.x && g.y === player.y) {
                    document.getElementById('status-display').innerText = "SPOTTED!";
                    document.getElementById('status-display').style.color = "#ef4444";
                    triggerGameOver("SPOTTED!", "You collided directly with a security guard.", "RETRY MISSION");
                    return;
                }
                const vision = getVisionTiles(g);
                for (let tile of vision) {
                    if (tile.x === player.x && tile.y === player.y) {
                        document.getElementById('status-display').innerText = "SPOTTED!";
                        document.getElementById('status-display').style.color = "#ef4444";
                        triggerGameOver("ALARM TRIGGERED!", "You stepped into a guard's spotlight cone.", "RETRY MISSION");
                        return;
                    }
                }
            }

            // Check Win / Next Level
            if (map[player.y][player.x] === 'E') {
                currentLevel++;
                if (currentLevel < levels.length) {
                    loadLevel(currentLevel);
                } else {
                    triggerGameOver("MISSION ACCOMPLISHED", `All facilities infiltrated in ${moves} total moves!`, "PLAY AGAIN");
                }
            }
        }

        document.addEventListener('keydown', (e) => {
            if (!gameActive) return;
            const map = levels[currentLevel].map;
            let nx = player.x;
            let ny = player.y;
            let moved = false;

            if (e.code === 'ArrowUp' || e.code === 'KeyW') { ny--; moved = true; }
            else if (e.code === 'ArrowDown' || e.code === 'KeyS') { ny++; moved = true; }
            else if (e.code === 'ArrowLeft' || e.code === 'KeyA') { nx--; moved = true; }
            else if (e.code === 'ArrowRight' || e.code === 'KeyD') { nx++; moved = true; }
            else if (e.code === 'Space') { moved = true; } // Wait 1 turn

            if (moved) {
                e.preventDefault();
                if (ny >= 0 && ny < GRID_SIZE && nx >= 0 && nx < GRID_SIZE && map[ny][nx] !== 1) {
                    player.x = nx;
                    player.y = ny;
                }
                updateTurn();
            }
        });

        function draw() {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            const map = levels[currentLevel].map;

            // Draw Grid & Walls
            for (let y = 0; y < GRID_SIZE; y++) {
                for (let x = 0; x < GRID_SIZE; x++) {
                    const px = x * TILE_SIZE;
                    const py = y * TILE_SIZE;

                    if (map[y][x] === 1) {
                        ctx.fillStyle = '#0f172a';
                        ctx.fillRect(px, py, TILE_SIZE, TILE_SIZE);
                        ctx.strokeStyle = '#334155';
                        ctx.strokeRect(px, py, TILE_SIZE, TILE_SIZE);
                    } else {
                        ctx.fillStyle = '#1e293b';
                        ctx.fillRect(px, py, TILE_SIZE, TILE_SIZE);
                        ctx.strokeStyle = 'rgba(255,255,255,0.03)';
                        ctx.strokeRect(px, py, TILE_SIZE, TILE_SIZE);
                    }

                    // Draw Exit Portal
                    if (map[y][x] === 'E') {
                        ctx.fillStyle = 'rgba(16, 185, 129, 0.25)';
                        ctx.fillRect(px + 6, py + 6, TILE_SIZE - 12, TILE_SIZE - 12);
                        ctx.strokeStyle = '#10b981';
                        ctx.lineWidth = 3;
                        ctx.strokeRect(px + 10, py + 10, TILE_SIZE - 20, TILE_SIZE - 20);
                        ctx.lineWidth = 1;
                    }
                }
            }

            // Draw Guard Vision Cones
            activeGuards.forEach(g => {
                const vision = getVisionTiles(g);
                vision.forEach(tile => {
                    ctx.fillStyle = 'rgba(250, 204, 21, 0.22)';
                    ctx.fillRect(tile.x * TILE_SIZE, tile.y * TILE_SIZE, TILE_SIZE, TILE_SIZE);
                });
            });

            // Draw Guards
            activeGuards.forEach(g => {
                const gx = g.x * TILE_SIZE + TILE_SIZE / 2;
                const gy = g.y * TILE_SIZE + TILE_SIZE / 2;

                ctx.beginPath();
                ctx.arc(gx, gy, TILE_SIZE * 0.32, 0, Math.PI * 2);
                ctx.fillStyle = '#ef4444';
                ctx.fill();
                ctx.strokeStyle = '#fca5a5';
                ctx.lineWidth = 2;
                ctx.stroke();
            });

            // Draw Player (Shadow Ninja)
            const plX = player.x * TILE_SIZE + TILE_SIZE / 2;
            const plY = player.y * TILE_SIZE + TILE_SIZE / 2;

            ctx.beginPath();
            ctx.arc(plX, plY, TILE_SIZE * 0.32, 0, Math.PI * 2);
            ctx.fillStyle = '#38bdf8';
            ctx.fill();
            ctx.strokeStyle = '#ffffff';
            ctx.lineWidth = 2;
            ctx.stroke();
        }
    </script>
</body>
</html>
"""

st.components.v1.html(game_html, height=740, scrolling=False)
