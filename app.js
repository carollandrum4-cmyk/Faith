const demos = {
  tutor: {
    title: 'A shortcut for 7 × 8',
    text: 'Seven times eight is fifty-six. Try remembering it as 5, 6, 7, 8: the answer is 56. Now you try: what is 8 × 8?',
    speech: 'Seven times eight is fifty-six. Try remembering it as five, six, seven, eight: the answer is fifty-six. Now you try: what is eight times eight?',
    lang: 'en-US'
  },
  teach: {
    title: 'Three Spanish greetings',
    text: 'Hola means hello. Buenos días means good morning. ¿Cómo estás? means how are you? Say them with Faith: hola, buenos días, ¿cómo estás?',
    speech: 'Hola. Buenos días. ¿Cómo estás?',
    lang: 'es-ES'
  },
  rhyme: {
    title: 'A multiplication rhyme',
    text: 'Seven times eight is fifty-six; remember that one, and you’re in the mix! Faith speaks this original rhyme aloud using your browser voice.',
    speech: 'Seven times eight is fifty-six; remember that one, and you’re in the mix!',
    lang: 'en-US'
  },
  dance: {
    title: 'Faith’s move-and-groove break',
    text: 'Let’s move: step to the right, clap twice, step to the left, and spin around. Ready? One, two, three, go!',
    speech: 'Let’s move: step to the right, clap twice, step to the left, and spin around. Ready? One, two, three, go!',
    lang: 'en-US'
  }
};

const voiceStatus = document.querySelector('#voice-status');
const voiceSelect = document.querySelector('#voice-select');
const voiceToggle = document.querySelector('#voice-toggle');
const stopButton = document.querySelector('#stop-button');
const speakButton = document.querySelector('#speak-button');
const replyPanel = document.querySelector('#reply-panel');
const replyTitle = document.querySelector('#reply-title');
const replyText = document.querySelector('#reply-text');

let voiceEnabled = true;
let currentDemo = null;
let availableVoices = [];
const speechSupported = 'speechSynthesis' in window && 'SpeechSynthesisUtterance' in window;

function setStatus(message) {
  voiceStatus.textContent = message;
}

function loadVoices() {
  if (!speechSupported) return;

  const selectedVoiceName = voiceSelect.value;
  availableVoices = window.speechSynthesis.getVoices();
  voiceSelect.replaceChildren(new Option('System default voice', ''));

  for (const voice of availableVoices) {
    voiceSelect.add(new Option(`${voice.name} (${voice.lang})`, voice.name));
  }

  if (availableVoices.some((voice) => voice.name === selectedVoiceName)) {
    voiceSelect.value = selectedVoiceName;
  }
}

function speak(demo) {
  if (!speechSupported || !voiceEnabled) return;

  window.speechSynthesis.cancel();
  const utterance = new SpeechSynthesisUtterance(demo.speech);
  const voice = availableVoices.find((item) => item.name === voiceSelect.value);
  utterance.lang = voice?.lang || demo.lang;
  if (voice) utterance.voice = voice;
  utterance.onstart = () => setStatus('Faith is speaking.');
  utterance.onend = () => setStatus('Voice replies are on. Choose another demo to hear Faith.');
  utterance.onerror = () => setStatus('Your browser could not play this voice. Try another voice or read the reply below.');
  window.speechSynthesis.speak(utterance);
}

function showDemo(name) {
  const demo = demos[name];
  if (!demo) return;

  currentDemo = demo;
  replyTitle.textContent = demo.title;
  replyText.textContent = demo.text;
  replyPanel.hidden = false;
  speakButton.disabled = !speechSupported;
  speakButton.focus({ preventScroll: true });

  if (voiceEnabled && speechSupported) {
    speak(demo);
  } else if (!speechSupported) {
    setStatus('Speech is not supported in this browser. You can still read Faith’s replies below.');
  }
}

for (const button of document.querySelectorAll('[data-demo]')) {
  button.addEventListener('click', () => showDemo(button.dataset.demo));
}

voiceToggle.addEventListener('click', () => {
  voiceEnabled = !voiceEnabled;
  voiceToggle.setAttribute('aria-pressed', String(voiceEnabled));
  voiceToggle.textContent = voiceEnabled ? 'Voice on' : 'Voice off';
  if (!voiceEnabled && speechSupported) {
    window.speechSynthesis.cancel();
    setStatus('Voice replies are off. Select a demo to read Faith’s reply.');
  } else if (voiceEnabled && speechSupported) {
    setStatus('Voice replies are on. Choose a demo to hear Faith.');
    if (currentDemo) speak(currentDemo);
  }
});

stopButton.addEventListener('click', () => {
  if (speechSupported) window.speechSynthesis.cancel();
  setStatus(voiceEnabled ? 'Speech stopped. Choose a demo to hear Faith.' : 'Voice replies are off.');
});

speakButton.addEventListener('click', () => {
  if (currentDemo && speechSupported) speak(currentDemo);
});

if (speechSupported) {
  loadVoices();
  window.speechSynthesis.addEventListener('voiceschanged', loadVoices);
  setStatus('Voice replies are on. Choose a demo to hear Faith.');
} else {
  voiceToggle.disabled = true;
  stopButton.disabled = true;
  voiceSelect.disabled = true;
  speakButton.disabled = true;
  setStatus('Speech is not supported in this browser. You can still read Faith’s replies below.');
}
