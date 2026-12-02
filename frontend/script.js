const chatBox = document.getElementById("chat-box");
const chatForm = document.getElementById("chat-form");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");
const resetBtn = document.getElementById("reset-btn");

function getGreeting() {
  const hour = new Date().getHours();
  if (hour < 12) return "Good Morning";
  if (hour < 17) return "Good Afternoon";
  return "Good Evening";
}

function setInitialGreeting() {
  const greetingEl = document.getElementById("greeting-text");
  if (greetingEl) {
    greetingEl.textContent = getGreeting();
  }
}

function hideWelcomeHero() {
  const hero = document.getElementById("welcome-hero");
  if (hero) {
    hero.style.display = "none";
  }
}

function showWelcomeHero() {
  chatBox.innerHTML = `
    <section id="welcome-hero" class="welcome-hero">
      <div class="hero-avatar-wrap">
        <img src="/logo/logo.png" alt="Rango Mascot" class="hero-logo" />
      </div>
      <p id="greeting-text" class="greeting-text">${getGreeting()}</p>
      <h1 class="hero-title">I am Rango! Here for your support.</h1>
      <p class="hero-subtitle">Ask me anything about Rahat's background, skills, projects, or CV.</p>
    </section>
  `;
}

function addMessage(text, sender) {
  hideWelcomeHero();
  const msgDiv = document.createElement("div");
  msgDiv.className = `message ${sender}`;
  msgDiv.textContent = text;
  chatBox.appendChild(msgDiv);
  chatBox.scrollTop = chatBox.scrollHeight;
  return msgDiv;
}

setInitialGreeting();

chatForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const message = userInput.value.trim();
  if (!message) return;

  addMessage(message, "user");
  userInput.value = "";
  sendBtn.disabled = true;

  const loadingMsg = addMessage("Thinking...", "bot");

  try {
    const response = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });

    if (!response.ok) {
      throw new Error(`Server error: ${response.status}`);
    }

    const data = await response.json();
    loadingMsg.textContent = data.reply;
  } catch (error) {
    loadingMsg.textContent = "Error: Could not reach the server.";
    console.error(error);
  } finally {
    sendBtn.disabled = false;
    userInput.focus();
  }
});

resetBtn.addEventListener("click", async () => {
  try {
    await fetch("/reset", { method: "POST" });
    showWelcomeHero();
  } catch (error) {
    console.error("Failed to reset chat:", error);
  }
});
