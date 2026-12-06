import streamlit as st

st.set_page_config(
    page_title="LUMEN | Bright 3D Labyrinth",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Hide Streamlit default UI elements for a clean immersive experience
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
    <title>LUMEN - 3D Minimalist Maze</title>
    <style>
        body { margin: 0; overflow: hidden; background: #f1f5f9; font-family: system-ui, -apple-system, sans-serif; color: #0f172a; user-select: none; }
        #ui { position: absolute; top: 0; left: 0; width: 100%; height: 100%; pointer-events: none; display: flex; flex-direction: column; justify-content: space-between; padding: 24px; box-sizing: border-box; }
        .interactive { pointer-events: auto; }
        #start-screen { position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: rgba(241, 245, 249, 0.95); display: flex; flex-direction: column; align-items: center; justify-content: center; z-index: 10; }
        h1 { font-size: 3.5rem; font-weight: 800; letter-spacing: -0.05em; margin-bottom: 0.2rem; color: #0ea5e9; }
        p { color: #475569; font-size: 1.1rem; margin-bottom: 2.5rem; text-align: center; max-width: 500px; }
        .btn { background: #0ea5e9; color: white; border: none; padding: 14px 36px; font-size: 1.1rem; font-weight: 700; border-radius: 8px; cursor: pointer; transition: all 0.2s; box-shadow: 0 4px 20px rgba(14, 165, 233, 0.3); }
        .btn:hover { background: #0284c7; transform: translateY(-2px); }
        #hud { display: none; justify-content: space-between; align-items: flex-start; width: 100%; }
        .hud-box { background: rgba(255, 255, 255, 0.85); backdrop-filter: blur(12px); border: 1px solid rgba(0, 0, 0, 0.1); padding: 12px 20px; border-radius: 12px; font-weight: 600; font-size: 0.95rem; box-shadow: 0 4px 12px rgba(0,0,0,0.05); }
        #minimap { width: 140px; height: 140px; background: rgba(255, 255, 255, 0.9); border: 1px solid rgba(0, 0, 0, 0.15); border-radius: 12px; position: relative; overflow: hidden; box-shadow: 0 4px 12px rgba(0,0,0,0.05); }
        #player-dot { position: absolute; width: 8px; height: 8px; background: #0ea5e9; border-radius: 50%; transform: translate(-50%, -50%); top: 50%; left: 50%; }
        #crosshair { position: absolute; top: 50%; left: 50%; width: 6px; height: 6px; background: #0f172a; border-radius: 50%; transform: translate(-50%, -50%); opacity: 0.7; pointer-events: none; display: none; }
        #message-overlay { position: absolute; top: 20%; left: 50%; transform: translateX(-50%); font-size: 1.5rem; font-weight: 800; color: #0ea5e9; text-shadow: 0 2px 10px rgba(255,255,255,0.8); display: none; }
    </style>
</head>
<body>
    <div id="start-screen" class="interactive">
        <h1>LUMEN</h1>
        <p>Navigate the bright minimalist maze, avoid traps, eliminate glowing threats, and find the core endpoint to escape.</p>
        <button class="btn" onclick="startGame()">START GAME</button>
    </div>

    <div id="crosshair"></div>
    <div id="message-overlay"></div>

    <div id="ui">
        <div id="hud">
            <div class="hud-box">Monsters Left: <span id="monster-count">3</span> | Health: <span id="health">100</span></div>
            <div id="minimap"><div id="player-dot"></div></div>
        </div>
        <div style="text-align: center; color: rgba(15,23,42,0.5); font-size: 0.85rem;">Controls: WASD / Arrow Keys to Move | Mouse to Look | Right-Click to Shoot</div>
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
        
        const monsters = [];
        const bullets = [];

        // Maze Map Blueprint (1 = Wall, 0 = Path, T = Trap, E = Endpoint, M = Monster spawn)
        const mapGrid = [
            [1,1,1,1,1,1,1,1,1,1],
            [1,0,0,0,1,0,0,0,0,1],
            [1,0,1,0,1,0,1,1,0,1],
            [1,0,1,0,0,0,0,1,0,1],
            [1,0,1,1,1,1,0,1,0,1],
            [1,0,0,0,0,1,0,0,0,1],
            [1,1,1,0,1,1,1,1,0,1],
            [1,0,0,0,0,0,0,1,0,1],
            [1,0,1,1,1,1,0,0,'E',1],
            [1,1,1,1,1,1,1,1,1,1]
        ];

        function startGame() {
            document.getElementById('start-screen').style.display = 'none';
            document.getElementById('hud').style.display = 'flex';
            document.getElementById('crosshair').style.display = 'block';
            gameActive = true;
            document.body.requestPointerLock();
        }

        function init() {
            scene = new THREE.Scene();
            scene.background = new THREE.Color(0xf1f5f9);
            scene.fog = new THREE.FogExp2(0xf1f5f9, 0.05);

            camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 1000);
            camera.position.set(2, 1.6, 2);

            renderer = new THREE.WebGLRenderer({ antialias: true });
            renderer.setSize(window.innerWidth, window.innerHeight);
            document.body.appendChild(renderer.domElement);

            clock = new THREE.Clock();

            // Bright Modern Lighting
            const ambientLight = new THREE.AmbientLight(0xffffff, 0.7);
            scene.add(ambientLight);

            const dirLight = new THREE.DirectionalLight(0xffffff, 0.6);
            dirLight.position.set(10, 20, 10);
            scene.add(dirLight);

            // Bright Floor
            const floorGeo = new THREE.PlaneGeometry(60, 60);
            const floorMat = new THREE.MeshStandardMaterial({ color: 0xe2e8f0, roughness: 0.8 });
            const floor = new THREE.Mesh(floorGeo, floorMat);
            floor.rotation.x = -Math.PI / 2;
            scene.add(floor);

            // Build Maze Blocks
            const wallMat = new THREE.MeshStandardMaterial({ color: 0xcbdfed, roughness: 0.4 });
            const boxGeo = new THREE.BoxGeometry(3, 4, 3);

            for (let z = 0; z < mapGrid.length; z++) {
                for (let x = 0; x < mapGrid[z].length; x++) {
                    if (mapGrid[z][x] === 1) {
                        let wall = new THREE.Mesh(boxGeo, wallMat);
                        wall.position.set((x - 5) * 3, 2, (z - 5) * 3);
                        scene.add(wall);
                    } else if (mapGrid[z][x] === 'E') {
                        // Endpoint marker
                        let endGeo = new THREE.BoxGeometry(1.5, 0.2, 1.5);
                        let endMat = new THREE.MeshStandardMaterial({ color: 0x10b981, emissive: 0x10b981 });
                        let endpoint = new THREE.Mesh(endGeo, endMat);
                        endpoint.position.set((x - 5) * 3, 0.1, (z - 5) * 3);
                        scene.add(endpoint);
                    }
                }
            }

            // Spawn Monsters
            const monsterGeo = new THREE.BoxGeometry(1.2, 2.5, 1.2);
            const monsterMat = new THREE.MeshStandardMaterial({ color: 0xef4444, roughness: 0.3, emissive: 0x7f1d1d });
            
            const spawnCoords = [{x: 7, z: 1}, {x: 2, z: 7}, {x: 7, z: 7}];
            spawnCoords.forEach(coord => {
                let monster = new THREE.Mesh(monsterGeo, monsterMat);
                monster.position.set((coord.x - 5) * 3, 1.25, (coord.z - 5) * 3);
                scene.add(monster);
                monsters.push(monster);
            });

            // Event Listeners
            document.addEventListener('keydown', onKeyDown);
            document.addEventListener('keyup', onKeyUp);
            document.addEventListener('mousemove', onMouseMove);
            document.addEventListener('mousedown', onMouseDown);
            document.addEventListener('contextmenu', e => e.preventDefault()); // Prevent right-click menu
            window.addEventListener('resize', onWindowResize);

            animate();
        }

        function onKeyDown(event) {
            if (!gameActive) return;
            switch (event.code) {
                case 'KeyW':
                case 'ArrowUp': moveForward = true; break;
                case 'KeyS':
                case 'ArrowDown': moveBackward = true; break;
                case 'KeyA':
                case 'ArrowLeft': moveLeft = true; break;
                case 'KeyD':
                case 'ArrowRight': moveRight = true; break;
            }
        }

        function onKeyUp(event) {
            switch (event.code) {
                case 'KeyW':
                case 'ArrowUp': moveForward = false; break;
                case 'KeyS':
                case 'ArrowDown': moveBackward = false; break;
                case 'KeyA':
                case 'ArrowLeft': moveLeft = false; break;
                case 'KeyD':
                case 'ArrowRight': moveRight = false; break;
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

        function onMouseDown(event) {
            if (!gameActive || event.button !== 2) return; // Right-click only

            // Shoot Projectile
            const bulletGeo = new THREE.SphereGeometry(0.15, 8, 8);
            const bulletMat = new THREE.MeshBasicMaterial({ color: 0x0ea5e9 });
            const bullet = new THREE.Mesh(bulletGeo, bulletMat);
            
            bullet.position.copy(camera.position);
            const vector = new THREE.Vector3();
            camera.getWorldDirection(vector);
            bullet.velocity = vector.multiplyScalar(30);
            scene.add(bullet);
            bullets.push(bullet);
        }

        function onWindowResize() {
            camera.aspect = window.innerWidth / window.innerHeight;
            camera.updateProjectionMatrix();
            renderer.setSize(window.innerWidth, window.innerHeight);
        }

        function showMessage(text, color="#0ea5e9") {
            const msg = document.getElementById('message-overlay');
            msg.innerText = text;
            msg.style.color = color;
            msg.style.display = 'block';
            setTimeout(() => { msg.style.display = 'none'; }, 3000);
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

                if (moveForward || moveBackward) velocity.z -= direction.z * 35.0 * delta;
                if (moveLeft || moveRight) velocity.x -= direction.x * 35.0 * delta;

                camera.translateX(velocity.x * delta);
                camera.translateZ(velocity.z * delta);

                // Update Minimap Player Dot
                const playerDot = document.getElementById('player-dot');
                playerDot.style.left = (50 + (camera.position.x * 3)) + '%';
                playerDot.style.top = (50 + (camera.position.z * 3)) + '%';

                // Update Bullets
                for (let i = bullets.length - 1; i >= 0; i--) {
                    let b = bullets[i];
                    b.position.addScaledVector(b.velocity, delta);

                    // Check Collision with Monsters
                    for (let j = monsters.length - 1; j >= 0; j--) {
                        let m = monsters[j];
                        if (b.position.distanceTo(m.position) < 1.5) {
                            scene.remove(m);
                            monsters.splice(j, 1);
                            scene.remove(b);
                            bullets.splice(i, 1);
                            monstersLeft--;
                            document.getElementById('monster-count').innerText = monstersLeft;
                            if (monstersLeft === 0) {
                                showMessage("All threats eliminated! Find the green endpoint.");
                            }
                            break;
                        }
                    }
                }

                // Check Win Condition (Endpoint)
                let gridX = Math.round(camera.position.x / 3 + 5);
                let gridZ = Math.round(camera.position.z / 3 + 5);
                if (gridZ >= 0 && gridZ < mapGrid.length && gridX >= 0 && gridX < mapGrid[0].length) {
                    if (mapGrid[gridZ][gridX] === 'E' && monstersLeft === 0) {
                        gameActive = false;
                        document.exitPointerLock();
                        showMessage("YOU ESCAPED! SUCCESS!", "#10b981");
                        setTimeout(() => location.reload(), 4000);
                    }
                }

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
