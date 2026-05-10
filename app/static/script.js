const ws = new WebSocket("ws://127.0.0.1:8000/ws");

const messages = document.getElementById("messages");

ws.onmessage = function(event) {
    const message = document.createElement("div");
    message.className = "message";
    message.textContent = event.data;

    messages.appendChild(message);
};

function sendMessage() {
    const input = document.getElementById("messageInput");

    ws.send(input.value);

    input.value = "";
}