const currentSession = "default_user";

function handleUserMessage() {
    const inputField = document.getElementById("user-input");
    let text = inputField.value.trim();
    if (!text) return;

    appendMessage("You", text);
    inputField.value = ""; 

    const chatArea = document.getElementById("chat-box");

    const oldTyping = document.getElementById("typing-indicator");
    if (oldTyping) oldTyping.remove();

    // Corrected: Use backticks for template literal
    const typingDiv = document.createElement("div");
    typingDiv.id = "typing-indicator";
    typingDiv.innerHTML = `<em>Mon-AI is typing...</em>`;
    chatArea.appendChild(typingDiv);
    chatArea.scrollTop = chatArea.scrollHeight;

    fetch("/get_response", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: text, sessionId: currentSession })
    })
    .then(res => res.json())
    .then(data => {
        setTimeout(() => {
            const typing = document.getElementById("typing-indicator");
            if (typing) typing.remove();
            appendMessage("Mon-AI", data.reply);

            if (data.crisis) showCrisisAlert();
        }, 800 + Math.random() * 800); 
    })
    .catch(err => {
        console.error("Error fetching AI response:", err);
        const typing = document.getElementById("typing-indicator");
        if (typing) typing.remove();
        appendMessage("Mon-AI", "Oops! Something went sideways. Wanna try that again?");
    });
}

function appendMessage(senderName, messageText) {
    const chatBox = document.getElementById("chat-box");
    const messageEl = document.createElement("div");
    messageEl.classList.add("message");

    // Corrected: Use backticks for template literal
    const color = senderName === "You" ? "#007bff" : "#2ecc71";
    messageEl.innerHTML = `<strong style="color: ${color}">${senderName}:</strong> ${messageText}`;

    chatBox.appendChild(messageEl);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function showCrisisAlert() {
    const popup = document.getElementById("crisisPopup");
    if (popup) popup.style.display = "flex";
}

window.addEventListener("load", () => {
    const inputField = document.getElementById("user-input");
    inputField.addEventListener("keypress", e => {
        if (e.key === "Enter") handleUserMessage();
    });

    const closeBtn = document.getElementById("closePopup");
    if (closeBtn) {
        closeBtn.addEventListener("click", () => {
            const popup = document.getElementById("crisisPopup");
            if (popup) popup.style.display = "none";
        });
    }
});
