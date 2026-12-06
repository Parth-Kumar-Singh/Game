import streamlit as st

st.set_page_config(
    page_title="Neon Labyrinth | 3D Maze Game",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Hide Streamlit default UI elements for a cleaner game experience
hide_streamlit_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    </style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# Embedded Three.js 3D Block-Based Game Engine
game_html = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>3D Minimalist Maze Game</title>
    <style>
        body { margin: 0; overflow: hidden; background: #0f172a; font-family: system-ui, -apple-system, sans-serif; color: #f8fafc; user-select: none; }
        #ui { position: absolute; top: 0; left: 0; width: 100%; height: 100%; pointer-events: none; display: flex; flex-direction: column; justify-content: space-between; padding: 24px; box-sizing: border-box; }
        .interactive { pointer-events: auto; }
        #start-screen { position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: rgba(15, 23, 42, 0.96); display: flex; flex-direction: column; align-items: center; justify-content: center; z-index: 10; }
        h1 { font-size: 3.5rem; font-weight: 800; letter-spacing: -0.05em; margin-bottom: 0.2rem; background: linear-gradient(to right, #38bdf8, #818cf8); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        p { color: #94a3b8; font-size: 1.1rem; margin-bottom: 2.5rem; }
        .btn { background: #38bdf8; color: #0f172a; border: none; padding: 14px 36px; font-size: 1.1rem; font-weight: 700; border-radius: 8px; cursor: pointer; transition: all 0.2s; box-shadow: 0 4px 20px rgba(56, 189, 248, 0.4); }
        .btn:hover { background: #0ea5e9; transform: translateY(-2px); box-shadow: 0 6px 24px rgba(56, 189, 248, 0.6); }
        #hud { display: none; justify-content: space-between; align-items: flex-start; width: 100%; }
        .hud-box { background: rgba(30, 41, 59, 0.75); backdrop-filter: blur(12px); border: 1px solid rgba(255, 255, 255, 0.1); padding: 12px 20px; border-radius: 12px; font-weight: 600; font-size: 0.95rem; }
        #minimap { width: 130px; height: 130px; background: rgba(15, 23, 42, 0.85); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 12px; position: relative; overflow: hidden; }
        #player-dot { position: absolute; width: 8px; height: 8px; background: #38bdf8; border-radius: 50%; transform: translate(-50%, -50%); top: 50%; left: 50%; }
        #crosshair { position: absolute; top: 50%; left: 50%; width: 6px; height: 6px; background: white; border-radius: 50%; transform: translate(-50%, -50%); opacity: 0.6; pointer-events: none; display: none; }
    </style>
</head>
<body>
    <div id="start-screen" class="interactive">
        <h1>NEON LABYRINTH</h1>
        <p>Eliminate all threats, avoid traps, and reach the core endpoint.</p>
        <button class="btn" onclick="startGame()">START GAME</button>
    </div>

    <div id="crosshair"></div>

    <div id="ui">
        <div id="hud">
            <div class="hud-box">Monsters Left: <span id="monster-count">3</span> | Health: <span id="health">100</span></div>
            <div id="minimap"><div id="player-dot"></div></div>
        </div>
        <div style="text-align: center; color: rgba(255,255,255,0.4); font-size: 0.85rem;">Controls: WASD to Move | Mouse to Look | Click to Shoot</div>
    </div>

    <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
    <script>
        let scene, camera, renderer, clock;
        let moveForward = false, moveBackward = false, moveLeft = false, moveRight = false;
        let velocity = new THREE.Vector3();
        let direction = new THREE.Vector3();
        let prevTime = performance.now();
        let gameActive = false;
        let health = 100;
        let monstersLeft = 3;

        function startGame() {
            document.getElementById('start-screen').style.display = 'none';
            document.getElementById('hud').style.display = 'flex';
            document.getElementById('crosshair').style.display = 'block';
            gameActive = true;
            document.body.requestPointerLock();
        }

        function init() {
            scene = new THREE.Scene();
            scene.background = new THREE.Color(0x0f172a);
            scene.fog = new THREE.FogExp2(0x0f172a, 0.04);

            camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 1000);
            camera.position.set(2, 1.6, 2);

            renderer = new THREE.WebGLRenderer({ antialias: true });
            renderer.setSize(window.innerWidth, window.innerHeight);
            document.body.appendChild(renderer.domElement);

            clock = new THREE.Clock();

            // Lighting
            const ambientLight = new THREE.AmbientLight(0xffffff, 0.4);
            scene.add(ambientLight);

            const pointLight = new THREE.PointLight(0x38bdf8, 1, 60);
            pointLight.position.set(0, 10, 0);
            scene.add(pointLight);

            // Floor
            const floorGeo = new THREE.PlaneGeometry(120, 120);
            const floorMat = new THREE.MeshStandardMaterial({ color: 0x1e293b, roughness: 0.9 });
            const floor = new THREE.Mesh(floorGeo, floorMat);
            floor.rotation.x = -Math.PI / 2;
            scene.add(floor);

            // Minimalist Block Walls
            const wallMat = new THREE.MeshStandardMaterial({ color: 0x334155, roughness: 0.5 });
            const boxGeo = newStudioProjects = new THREE.BoxGeometry(3, 4, 3);

            for(let i = -15; i <= 15; i += 6) {
                let wall = new THREE.Mesh(boxGeo, wallMat);
                wall.position.set(i, 2, -8);
                scene.add(wall);
            }

            // Event Listeners
            document.addEventListener('keydown', onKeyDown);
            document.addEventListener('keyup', onKeyUp);
            document.addEventListener('mousemove', onMouseMove);
            window.addEventListener('resize', onWindowResize);

            animate();
        }

        function onKeyDown(event) {
            if (!gameActive) return;
            switch (event.code) {
                case 'KeyW': moveForward = true; break;
                case 'KeyS': moveBackward = true; break;
                case 'KeyA': moveLeft = true; break;
                case 'KeyD': moveRight = true; break;
            }
        }

        function onKeyUp(event) {
            switch (event.code) {
                case 'KeyW': moveForward = false; break;
                case 'KeyS': moveBackward = false; break;
                case 'KeyA': moveLeft = false; break;
                case 'KeyD': moveRight = false; break;
            }
        }

        let euler = new THREE.Euler(0, 0, 0, 'YXZ');
        function onMouseMove(event) {
            if (!gameActive || document.pointerLockElement !== document.body) return;
            const movementX = event.movementX || event.mozMovementX || 0;
            const movementY = event.movementY || event.mozMovementY || 0;

            euler.setFromQuaternion(camera.quaternion);
            euler.y -= movementX * 0.002;
            euler.x -= movementY * 0.002;
            euler.x = Math.max(-Math.PI / 2, Math.min(Math.PI / 2, euler.x));
            camera.quaternion.setFromEuler(euler);
        }

        function onWindowResize() {
            camera.aspect = window.innerWidth / window.innerHeight;
            camera.updateProjectionMatrix();
            renderer.setSize(window.innerWidth, window.innerHeight);
        }

        function animate() {
            requestAnimationFrame(animate);

            if (gameActive) {
                const time = performance.now();
                const delta = (time - prevTime) / 1000;

                velocity.x -= velocity.x * 10.0 * delta;
                velocity.z -= velocity.z * 10.0 * delta;

                direction.z = Number(moveForward) - Number(moveBackward);
                direction.x = Number(moveRight) - Number(moveLeft);
                direction.normalize();

                if (moveForward || moveBackward) velocity.z -= direction.z * 40.0 * delta;
                if (moveLeft || moveRight) velocity.x -= direction.x * 40.0 * delta;

                camera.translateX(velocity.x * delta);
                camera.translateZ(velocity.z * delta);

                prevTime = time;
            }

            renderer.render(scene, camera);
        }

        init();
    </script>
</body>
</html>
"""

st.components.v1.html(game_html, height=750, scrolling=False)