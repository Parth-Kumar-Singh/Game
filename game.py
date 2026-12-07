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

game_html = """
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
        .badge { padding: 3px 8px; border-radius: 4px; font-weight: 700; font-size: 0.75rem; }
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

        // Web Audio Synth for Tactical Sound Effects
        const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
        function playTone(freq, type, duration, vol=0.1) {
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
        }

        // Tile Legend:
        // 0 = Floor, 1 = Wall, S = Smoke (Hiding spot), L = Timed Laser, T = Hack Terminal, E = Exit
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
