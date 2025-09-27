window.addEventListener("DOMContentLoaded", () => {
  console.log("✅ JS Loaded");

  // -----------------------------
  // Grab HTML elements
  // -----------------------------
  const sendBtn = document.getElementById("sendBtn");
  const userInput = document.getElementById("userInput");
  const chatMessages = document.getElementById("chatMessages");
  const typingIndicator = document.getElementById("typingIndicator");
  const fileInput = document.getElementById("fileInput");

  // -----------------------------
  // Initialize WebLLM
  // -----------------------------
  const webllm = new WebLLM();

  // -----------------------------
  // Add message to chat
  // -----------------------------
  function addMessage(text, sender) {
    const msgDiv = document.createElement("div");
    msgDiv.classList.add("message", sender);

    const bubble = document.createElement("div");
    bubble.classList.add("message-bubble");
    bubble.innerText = text;

    if (sender === "bot") {
      const avatar = document.createElement("div");
      avatar.classList.add("bot-avatar");
      avatar.innerText = "🤖";
      msgDiv.appendChild(avatar);
    }

    msgDiv.appendChild(bubble);
    chatMessages.appendChild(msgDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
  }

  // -----------------------------
  // Typing indicator
  // -----------------------------
  function showTyping() {
    typingIndicator.style.display = "flex";
  }
  function hideTyping() {
    typingIndicator.style.display = "none";
  }

  // -----------------------------
  // Fetch medicine info from backend
  // -----------------------------
  async function fetchMedicineInfo(medicineName) {
    try {
      const response = await fetch("http://127.0.0.1:5000/get_medicine_info", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ medicine: medicineName })
      });
      const data = await response.json();
      if (data.found) {
        return `✅ Merits: ${data.merits}\n⚠️ Demerits: ${data.demerits}`;
      } else {
        return await generateLLMAnswer(medicineName);
      }
    } catch (err) {
      console.error("Fetch error:", err);
      return "❌ Failed to connect to backend.";
    }
  }

  // -----------------------------
  // WebLLM fallback
  // -----------------------------
  async function generateLLMAnswer(medicineName) {
    const prompt = `Give short merits and demerits of the medicine "${medicineName}" in two bullet points.`;
    const llmOutput = await webllm.chat.prompt(prompt);
    return `🤖 WebLLM Suggestion:\n${llmOutput}`;
  }

  // -----------------------------
  // Send message
  // -----------------------------
  async function sendMessage() {
    const text = userInput.value.trim();
    if (!text) return;

    addMessage(text, "user");
    userInput.value = "";
    showTyping();

    const botReply = await fetchMedicineInfo(text);
    hideTyping();
    addMessage(botReply, "bot");
  }

  // -----------------------------
  // Send button & Enter key
  // -----------------------------
  sendBtn.addEventListener("click", sendMessage);
  userInput.addEventListener("keypress", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  });

  // -----------------------------
  // Camera / Image upload
  // -----------------------------
  document.getElementById("cameraBtn").addEventListener("click", () => fileInput.click());
  fileInput.addEventListener("change", async (e) => {
    const file = e.target.files[0];
    if (!file) return;
    showTyping();

    // Demo: you can later send file to backend OCR
    setTimeout(() => {
      hideTyping();
      addMessage("📷 Image uploaded (OCR not implemented in demo).", "bot");
    }, 1000);
  });

  // -----------------------------
  // Voice input
  // -----------------------------
  const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
  recognition.lang = "en-US";
  recognition.interimResults = false;

  document.getElementById("voiceBtn").addEventListener("click", () => {
    recognition.start();
  });

  recognition.addEventListener("result", (e) => {
    const transcript = e.results[0][0].transcript;
    userInput.value = transcript;
    sendMessage();
  });

});
