const responseBox = document.getElementById("response");
const talkButton = document.getElementById("talkButton");

const synth = window.speechSynthesis;
const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

if (!SpeechRecognition) {
  alert("Sorry, your browser doesn't support speech recognition.");
}

talkButton.addEventListener("click", () => {
  const recognition = new SpeechRecognition();
  recognition.lang = "en-US";
  recognition.interimResults = false;
  recognition.maxAlternatives = 1;

  responseBox.textContent = "🎙 Listening...";

  recognition.start();

  recognition.onresult = function(event) {
    const transcript = event.results[0][0].transcript;
    responseBox.textContent = `You said: ${transcript}`;
    sendToMello(transcript);
  };

  recognition.onerror = function(event) {
    responseBox.textContent = "❌ Sorry, I couldn't hear that.";
    console.error(event.error);
  };
});

function sendToMello(message) {
  fetch("/ask", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message })
  })
    .then(res => res.json())
    .then(data => {
      const reply = data.reply;

      // 💡 Handle reminder specially
      if (reply.startsWith("REMINDER::")) {
        const parts = reply.split("::");
        const delayInSeconds = parseInt(parts[1]);
        const task = parts[2];

        // Set reminder using JavaScript timer
        setTimeout(() => {
          speakText(`🔔 Reminder: ${task}`);
          alert(`🔔 Reminder: ${task}`);
        }, delayInSeconds * 1000);

        responseBox.textContent = `⏰ Okay! I will remind you to ${task} in ${delayInSeconds / 60} minutes`;
        return;
      }

      responseBox.textContent = `Mello says: ${reply}`;
      speakText(reply);
    })
    .catch(err => {
      responseBox.textContent = "💥 Mello crashed... check the console!";
      console.error(err);
    });
}

function speakText(text) {
  const utter = new SpeechSynthesisUtterance(text);
  utter.voice = synth.getVoices().find(v => v.name.includes("Google") || v.lang === "en-US");
  utter.rate = 1;
  synth.speak(utter);
}
