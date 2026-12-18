let currentTopic = 0, clues = 0, score = 0, answered = {};
const topics = document.querySelectorAll(".topic");
const tabs = document.querySelectorAll(".tab");

function getDistinctVoices() {
  const voices = window.speechSynthesis.getVoices();
  const enVoices = voices.filter(v => v.lang.startsWith("en"));
  return {
    scammer: enVoices[0] || null,
    instructor: enVoices[1] || enVoices[0] || null
  };
}

window.speechSynthesis.onvoiceschanged = getDistinctVoices;

function showTopic(n) {
  window.speechSynthesis.cancel();
  topics[currentTopic].classList.remove("active");
  tabs[currentTopic].classList.remove("active");
  currentTopic = n;
  topics[currentTopic].classList.add("active");
  tabs[currentTopic].classList.add("active");
}

function playVoiceScenario(scamText, explainText, outId) {
  window.speechSynthesis.cancel();
  const box = document.getElementById(outId);
  const v = getDistinctVoices();

  box.innerHTML = "<b style='color:#dc2626;'>🔊 [Simulated Phishing Voice]:</b> <i>\"" + scamText + "\"</i>";

  const u1 = new SpeechSynthesisUtterance(scamText);
  if (v.scammer) u1.voice = v.scammer;
  u1.pitch = 0.78;
  u1.rate = 1.12;

  u1.onend = function() {
    box.innerHTML += "<br><br><b style='color:#0284c7;'>🎓 [Instructor Breakdown]:</b> " + explainText;
    const u2 = new SpeechSynthesisUtterance("Instructor breakdown: " + explainText);
    if (v.instructor) u2.voice = v.instructor;
    u2.pitch = 1.15;
    u2.rate = 0.95;
    window.speechSynthesis.speak(u2);
  };
  window.speechSynthesis.speak(u1);
}

function stopAudio() {
  window.speechSynthesis.cancel();
}

function spotClue(el, tip) {
  if (!el.classList.contains("found")) {
    el.classList.add("found");
    clues++;
    document.getElementById("clue-msg").innerHTML = "Red Flags Found: <b>" + clues + " / 4</b> — " + tip;
    window.speechSynthesis.cancel();
    const u = new SpeechSynthesisUtterance("Good catch! " + tip);
    u.pitch = 1.15;
    window.speechSynthesis.speak(u);
  }
}

function checkQuiz(q, ok) {
  window.speechSynthesis.cancel();
  const v = getDistinctVoices();
  const msgText = ok
    ? "Great job! You nailed that one!"
    : "Not quite! Look closely at the warning signs and try again.";

  document.getElementById("qfb" + q).innerHTML = ok
    ? "<span style='color:#16a34a; font-weight:bold;'>✅ Great job! You nailed that one!</span>"
    : "<span style='color:#dc2626; font-weight:bold;'>❌ Not quite! Look closely at the warning signs and try again.</span>";

  const feedbackVoice = new SpeechSynthesisUtterance(msgText);
  if (v.instructor) feedbackVoice.voice = v.instructor;
  feedbackVoice.pitch = ok ? 1.2 : 0.95;
  feedbackVoice.rate = 1.0;
  window.speechSynthesis.speak(feedbackVoice);

  if (!answered[q]) { answered[q] = true; if (ok) score++; }
  document.getElementById("qscore").innerText = "Course Exam Score: " + score + " / 3";
}
