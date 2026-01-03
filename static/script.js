async function send() {
    const input = document.getElementById("input");
    const message = input.value;
    if (!message) return;

    const chatbox = document.getElementById("chatbox");
    chatbox.innerHTML += `<p><b>You:</b> ${message}</p>`;

    const response = await fetch("/get", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message })
    });

    const data = await response.json();
    chatbox.innerHTML += `<p><b>Bot:</b> ${data.reply}</p>`;

    input.value = "";
    chatbox.scrollTop = chatbox.scrollHeight;
}
