let currentBot = "smarty";

/* Switch Personality */
function setBot(bot){
    currentBot = bot;
    document.body.className = bot;
}

/* Wait until DOM loads */
document.addEventListener("DOMContentLoaded", () => {
    const input = document.getElementById("input");

    input.addEventListener("keydown", function(e){
        if(e.key === "Enter"){
            e.preventDefault();
            send();
        }
    });
});

/* Send Message */
async function send(){
    const input = document.getElementById("input");
    const msg = input.value.trim();

    if(!msg) return;

    appendMessage("user", msg);
    input.value = "";

    try {
        const res = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: msg,
                personality: currentBot
            })
        });

        let data;
try {
    data = await res.json();
} catch {
    const text = await res.text();
    console.error("Non JSON response:", text);
    appendMessage("bot", "(Server returned invalid response)");
    return;
}

        appendMessage("bot", data.reply || "(No reply)");

    } catch(err){
        console.error("Fetch error:", err);
        appendMessage("bot", "(Server connection failed)");
    }
}

/* Add message bubble */
function appendMessage(type, text){
    const container = document.getElementById("messages");

    const div = document.createElement("div");
    div.className = `msg ${type}`;
    div.innerText = text;

    container.appendChild(div);
    container.scrollTop = container.scrollHeight;
}