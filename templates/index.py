<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SirWilliam Chat</title>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/socket.io/4.0.1/socket.io.js"></script>
    <style>
        * { box-sizing: border-box; }
        body { font-family: 'Georgia', serif; background: #1a1a2e; margin: 0; display: flex; justify-content: center; align-items: center; height: 100vh; }
        
        /* Pantalla de Bienvenida */
        #pantalla-inicio { position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: #16213e; display: flex; flex-direction: column; justify-content: center; align-items: center; z-index: 100; color: #e94560; }
        #pantalla-inicio h1 { font-size: 3em; margin-bottom: 20px; text-shadow: 2px 2px #0f3460; }
        #pantalla-inicio input { padding: 15px; border-radius: 5px; border: none; width: 280px; margin-bottom: 15px; font-size: 1.1em; outline: none; }
        #btn-entrar { background: #e94560; color: white; border: none; padding: 12px 30px; border-radius: 5px; cursor: pointer; font-size: 1.1em; font-weight: bold; transition: 0.3s; }
        #btn-entrar:hover { background: #ff2e63; transform: scale(1.05); }

        /* Contenedor del Chat */
        #chat-container { display: none; width: 100%; max-width: 500px; height: 85vh; background: #0f3460; flex-direction: column; border-radius: 10px; border: 2px solid #e94560; overflow: hidden; }
        #header { background: #16213e; color: #e94560; padding: 15px; text-align: center; font-size: 1.5em; border-bottom: 2px solid #e94560; }
        #mensajes { flex: 1; padding: 20px; overflow-y: auto; display: flex; flex-direction: column; gap: 12px; background: #1a1a2e; }
        
        /* Burbujas */
        .bubble { background: #16213e; padding: 10px 15px; border-radius: 8px; width: fit-content; max-width: 85%; color: #eeeeee; border-left: 4px solid #e94560; box-shadow: 2px 2px 10px rgba(0,0,0,0.3); }
        .user-name { font-weight: bold; font-size: 0.85em; display: block; margin-bottom: 4px; text-transform: uppercase; }
        
        /* Área de escritura */
        #input-area { padding: 20px; background: #16213e; display: flex; gap: 10px; }
        #texto { flex: 1; padding: 12px; border: 1px solid #e94560; background: #1a1a2e; color: white; border-radius: 5px; outline: none; }
        #btn-enviar { background: #e94560; color: white; border: none; padding: 10px 20px; border-radius: 5px; cursor: pointer; font-weight: bold; }
    </style>
</head>
<body>

<div id="pantalla-inicio">
    <h1>SirWilliam Chat 🎩</h1>
    <input type="text" id="nombre-input" placeholder="¿Vuestro nombre, caballero?" autocomplete="off">
    <button id="btn-entrar" onclick="entrar()">Entrar al Salón</button>
</div>

<div id="chat-container">
    <div id="header">SirWilliam Chat 🎩</div>
    <div id="mensajes"></div>
    <div id="input-area">
        <input type="text" id="texto" placeholder="Escribid un mensaje..." autocomplete="off">
        <button id="btn-enviar" onclick="enviar()">Enviar</button>
    </div>
</div>

<script>
    const socket = io();
    let miNombre = "";
    let miColor = "";

    // Generar un color aleatorio brillante para el usuario
    const colores = ['#FFD700', '#ADFF2F', '#00FFFF', '#FF69B4', '#FFA500', '#DA70D6', '#00FF7F'];
    miColor = colores[Math.floor(Math.random() * colores.length)];

    function entrar() {
        const inputNombre = document.getElementById('nombre-input');
        if (inputNombre.value.trim() !== "") {
            miNombre = inputNombre.value;
            document.getElementById('pantalla-inicio').style.display = 'none';
            document.getElementById('chat-container').style.display = 'flex';
        }
    }

    function enviar() {
        const inputMsg = document.getElementById('texto');
        if (inputMsg.value.trim() !== "") {
            socket.send({ usuario: miNombre, msg: inputMsg.value, color: miColor });
            inputMsg.value = "";
        }
    }

    socket.on('message', (data) => {
        const caja = document.getElementById('mensajes');
        const div = document.createElement('div');
        div.className = 'bubble';
        
        // Si es un objeto nuevo, usamos sus propiedades. Si es texto viejo, lo ponemos normal.
        if (data.usuario) {
            div.innerHTML = `<span class="user-name" style="color: ${data.color}">${data.usuario}</span>${data.msg}`;
        } else {
            div.textContent = data;
        }
        
        caja.appendChild(div);
        caja.scrollTop = caja.scrollHeight;
    });

    // Tecla Enter
    document.getElementById('nombre-input').addEventListener("keypress", (e) => { if (e.key === "Enter") entrar(); });
    document.getElementById('texto').addEventListener("keypress", (e) => { if (e.key === "Enter") enviar(); });
</script>

</body>
</html>