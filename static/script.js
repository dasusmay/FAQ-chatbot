const chatWindow = document.getElementById("chatWindow");
const chatForm = document.getElementById("chatForm");
const userInput = document.getElementById("userInput");
const quickReplies = document.getElementById("quickReplies");

function addMessage(text, sender, meta = null) {
    const msgDiv = document.createElement("div");
    msgDiv.className = `message ${sender}`;

    const bubble = document.createElement("div");
    bubble.className = "bubble";
    bubble.textContent = text;

    msgDiv.appendChild(bubble);

    if (meta) {
        const metaDiv = document.createElement("div");
        metaDiv.className = "meta";
        metaDiv.textContent = meta;
        msgDiv.appendChild(metaDiv);
    }

    chatWindow.appendChild(msgDiv);
    chatWindow.scrollTop = chatWindow.scrollHeight;
}

function showTyping() {
    const msgDiv = document.createElement("div");
    msgDiv.className = "message bot typing-indicator";
    msgDiv.id = "typingIndicator";
    const bubble = document.createElement("div");
    bubble.className = "bubble";
    bubble.textContent = "Typing...";
    msgDiv.appendChild(bubble);
    chatWindow.appendChild(msgDiv);
    chatWindow.scrollTop = chatWindow.scrollHeight;
}

function removeTyping() {
    const el = document.getElementById("typingIndicator");
    if (el) el.remove();
}

async function sendMessage(text) {
    if (!text.trim()) return;

    addMessage(text, "user");
    userInput.value = "";
    showTyping();

    try {
        const res = await fetch("/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: text })
        });
        const data = await res.json();

        removeTyping();

        const confidencePct = Math.round((data.confidence || 0) * 100);
        const metaText = data.matched_question
            ? `Matched: "${data.matched_question}" · confidence ${confidencePct}%`
            : null;

        addMessage(data.answer, "bot", metaText);
    } catch (err) {
        removeTyping();
        addMessage("Sorry, something went wrong. Please try again.", "bot");
    }
}

chatForm.addEventListener("submit", (e) => {
    e.preventDefault();
    sendMessage(userInput.value);
});

quickReplies.addEventListener("click", (e) => {
    if (e.target.classList.contains("chip")) {
        sendMessage(e.target.textContent);
    }
});
