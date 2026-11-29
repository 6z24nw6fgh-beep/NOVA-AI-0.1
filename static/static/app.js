
const form = document.getElementById("chat-form");
const input = document.getElementById("message");
const chat = document.getElementById("chat");

let busy = false;

function addMessage(sender, message) {
    const bubble = document.createElement("div");

    bubble.style.cssText = `
        padding: 14px 17px;
        margin: 12px 0;
        max-width: 85%;
        width: fit-content;
        border-radius: 14px;
        line-height: 1.6;
        white-space: pre-wrap;
        overflow-wrap: anywhere;
        ${sender === "You"
            ? "margin-left:auto;background:#5925a5;color:white;"
            : "margin-right:auto;background:#21152f;color:#eee4ff;border:1px solid #59328a;"}
    `;

    const name = document.createElement("strong");
    name.textContent = sender + " ";

    const content = document.createElement("span");
    content.textContent = message;

    bubble.append(name, content);
    chat.appendChild(bubble);
    chat.scrollTop = chat.scrollHeight;

    return bubble;
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const message = input.value.trim();

    if (!message || busy) return;

    busy = true;
    input.value = "";

    addMessage("You", message);

    const loading = addMessage("NOVA", "COMET 1 is thinking...");

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || data.reply || "Server error");
        }

        loading.querySelector("span").textContent =
            data.reply || "I couldn't generate a response.";

    } catch (error) {
        loading.querySelector("span").textContent =
            "Connection error: " + error.message;
    } finally {
        busy = false;
        input.focus();
        chat.scrollTop = chat.scrollHeight;
    }
});
