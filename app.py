import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(layout="wide")

html_code = """
<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lingo Kelas 9 - SMPN 3 Soreang</title>
<script src="https://cdn.tailwindcss.com"></script>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/fredoka@5.0.1/index.min.css">
<style>
  * { font-family: 'Fredoka', system-ui, sans-serif; }
  body { background: #131f24; }
  
  .btn-primary {
    background: #58cc02;
    box-shadow: 0 4px 0 #58a700;
    transition: all 0.1s;
  }
  .btn-primary:hover { filter: brightness(1.05); }
  .btn-primary:active {
    transform: translateY(4px);
    box-shadow: 0 0 0 #58a700;
  }
  
  .class-card {
    background: #1b2b32;
    border: 3px solid #37464f;
    border-bottom-width: 6px;
    border-radius: 20px;
    padding: 24px;
    cursor: pointer;
    transition: all 0.2s;
  }
  .class-card:hover {
    transform: translateY(-4px);
    border-color: #58cc02;
  }
  .class-card:active {
    transform: translateY(2px);
    border-bottom-width: 3px;
  }
  
  .lesson-node {
    width: 72px;
    height: 72px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    transition: all 0.2s;
    position: relative;
  }
  .lesson-node.locked {
    background: #37464f;
    box-shadow: 0 6px 0 #2b3a42;
    cursor: not-allowed;
    opacity: 0.7;
  }
  .lesson-node.available {
    background: #58cc02;
    box-shadow: 0 6px 0 #58a700;
    animation: pulse 2s infinite;
  }
  .lesson-node.completed {
    background: #ffc800;
    box-shadow: 0 6px 0 #d4a700;
  }
  .lesson-node:not(.locked):hover { transform: scale(1.05); }
  .lesson-node:not(.locked):active {
    transform: translateY(6px);
    box-shadow: 0 0 0;
  }
  
  @keyframes pulse {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.03); }
  }
  
  .option-btn {
    background: #1b2b32;
    border: 2px solid #37464f;
    border-bottom-width: 4px;
    transition: all 0.15s;
  }
  .option-btn:hover {
    background: #243a44;
    border-color: #4a6070;
  }
  .option-btn.selected {
    background: #1c4d6b;
    border-color: #40a0df;
    color: #84d8ff;
  }
  .option-btn.correct {
    background: #1c4d2b;
    border-color: #58cc02;
    color: #89e219;
  }
  .option-btn.wrong {
    background: #4d2b1c;
    border-color: #ff4b4b;
    color: #ff8787;
  }
  
  .progress-fill {
    background: #58cc02;
    transition: width 0.5s ease;
  }
  
  .heart { color: #ff4b4b; }
  .gem { color: #1cb0f6; }
  .flame { color: #ff9600; }
  
  .fade-in { animation: fadeIn 0.3s ease; }
  @keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
  }
  
  .slide-up { animation: slideUp 0.4s cubic-bezier(0.34, 1.56, 0.64, 1); }
  @keyframes slideUp {
    from { transform: translateY(100%); }
    to { transform: translateY(0); }
  }
  
  .bounce-in { animation: bounceIn 0.5s cubic-bezier(0.34, 1.56, 0.64, 1); }
  @keyframes bounceIn {
    0% { transform: scale(0); opacity: 0; }
    100% { transform: scale(1); opacity: 1; }
  }
  
  .school-badge {
    background: linear-gradient(135deg, #1cb0f6 0%, #0095d6 100%);
    border: 3px solid #0077a8;
    box-shadow: 0 6px 0 #005a80;
  }
  
  ::-webkit-scrollbar { width: 8px; }
  ::-webkit-scrollbar-track { background: #131f24; }
  ::-webkit-scrollbar-thumb { background: #37464f; border-radius: 4px; }
</style>
</head>
<body class="min-h-screen text-white">

<div id="app"></div>

<script>
// ============ MATERI KELAS 9 SMPN 3 SOREANG ============
const courseData = {
  units: [
    {
      title: "Congratulation & Hope",
      subtitle: "Ungkapan selamat & harapan",
      color: "#ff9600",
      lessons: [
        {
          id: 1,
          icon: "🎉",
          title: "Congratulation",
          questions: [
            { type: "choice", prompt: "Mana ungkapan congratulation yang tepat?", options: ["I'm sorry to hear that", "Congratulations on your success!", "Don't worry about it", "See you later"], correct: 1 },
            { type: "choice", prompt: "'Well done!' artinya?", options: ["Selamat tinggal", "Kerja bagus!", "Tolong", "Maaf"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: 'Congratulations ___ your graduation!'", answer: "on", hint: "Preposisi setelah congratulations" },
            { type: "choice", prompt: "Respon yang tepat untuk 'I passed the exam!':", options: ["That's terrible", "Congratulations!", "I'm sorry", "Never mind"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: 'You ___ it! You worked so hard.' (pujian)", answer: "deserve", hint: "Kata kerja = pantas mendapat" },
          ]
        },
        {
          id: 2,
          icon: "🌟",
          title: "Hope Expression",
          questions: [
            { type: "choice", prompt: "Mana ungkapan hope yang benar?", options: ["I hope you get better soon", "I hope you got better yesterday", "I hope you are getting worse", "I hoped you well"], correct: 0 },
            { type: "fill", prompt: "Lengkapi: 'I hope she ___ the competition.' (menang)", answer: "wins", hint: "Simple present setelah 'hope'" },
            { type: "choice", prompt: "'I hope you pass the test' berarti?", options: ["Aku harap kamu gagal", "Aku harap kamu lulus", "Aku harap kamu sakit", "Aku harap kamu pergi"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: 'We hope that the weather ___ nice tomorrow.'", answer: "will be", hint: "Future tense" },
            { type: "choice", prompt: "Struktur 'hope' yang BENAR:", options: ["I hope to see you", "I hope seeing you", "I hope saw you", "I hope seen you"], correct: 0 },
          ]
        },
        {
          id: 3,
          icon: "💬",
          title: "Practice",
          questions: [
            { type: "choice", prompt: "Temanmu ulang tahun. Ungkapan yang tepat:", options: ["Good luck!", "Happy birthday!", "Get well soon!", "Safe travels!"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: 'I hope you ___ a wonderful day.'", answer: "have", hint: "Kata kerja dasar" },
            { type: "choice", prompt: "'Fingers crossed!' biasanya diucapkan saat?", options: ["Menyatakan harapan", "Menyatakan sedih", "Menyatakan marah", "Menyatakan bosan"], correct: 0 },
            { type: "fill", prompt: "Lengkapi: '___ on your new job!' (ucapan selamat)", answer: "Congratulations", hint: "Kata awal ucapan selamat" },
            { type: "choice", prompt: "Respon untuk 'I got the scholarship!':", options: ["What a pity", "That's awesome! Congrats!", "I don't care", "Too bad"], correct: 1 },
          ]
        }
      ]
    },
    {
      title: "Imperative Sentences",
      subtitle: "Kalimat perintah & larangan",
      color: "#1cb0f6",
      lessons: [
        {
          id: 4,
          icon: "⚠️",
          title: "Basic Imperative",
          questions: [
            { type: "choice", prompt: "Mana yang merupakan kalimat imperative?", options: ["I am studying", "Open the door, please!", "Are you happy?", "She was running"], correct: 1 },
            { type: "choice", prompt: "Imperative sentence biasanya dimulai dengan?", options: ["Subject (I, You)", "Verb dasar (Base verb)", "To be", "Past tense verb"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: '___ quietly in the library!' (berbicara)", answer: "Speak", hint: "Base verb = berbicara" },
            { type: "choice", prompt: "Larangan 'Jangan lari!' dalam imperative:", options: ["You don't run!", "Not run!", "Don't run!", "No run!"], correct: 2 },
            { type: "fill", prompt: "Lengkapi: '___ your homework before dinner!' (kerjakan)", answer: "Do", hint: "Base verb = mengerjakan" },
          ]
        },
        {
          id: 5,
          icon: "🚫",
          title: "Negative Imperative",
          questions: [
            { type: "choice", prompt: "Bentuk negatif imperative yang benar:", options: ["Not touch it", "Don't touch it", "No touch it", "Doesn't touch it"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: '___ be late for school!'", answer: "Don't", hint: "Negatif imperative" },
            { type: "choice", prompt: "'Don't forget to call me' artinya?", options: ["Jangan panggil aku", "Jangan lupa meneleponku", "Jangan telepon aku", "Lupa meneleponku"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: '___ touch the wire! It's dangerous!'", answer: "Don't", hint: "Larangan" },
            { type: "choice", prompt: "Imperative negatif dengan 'Never':", options: ["Never you lie", "Never lie to me", "Don't never lie", "Not never lie"], correct: 1 },
          ]
        },
        {
          id: 6,
          icon: "📝",
          title: "Imperative in Context",
          questions: [
            { type: "choice", prompt: "Instruksi resep: '___ the eggs and sugar together.'", options: ["Mixing", "Mixed", "Mix", "To mix"], correct: 2 },
            { type: "fill", prompt: "Lengkapi: '___ me a favor, please.' (lakukan)", answer: "Do", hint: "Base verb = melakukan" },
            { type: "choice", prompt: "Instruksi di kelas yang tepat:", options: ["You are opening your book", "Opened your book", "Open your book, please", "Opening book"], correct: 2 },
            { type: "fill", prompt: "Lengkapi: '___ careful when crossing the street!'", answer: "Be", hint: "Be + adjective" },
            { type: "choice", prompt: "Imperative untuk sopan:", options: ["Sit down now!", "Sit down, please", "You sit down!", "Sitting down!"], correct: 1 },
          ]
        }
      ]
    },
    {
      title: "Simple Past Tense",
      subtitle: "Kejadian masa lampau",
      color: "#ce82ff",
      lessons: [
        {
          id: 7,
          icon: "⏰",
          title: "Regular Verbs",
          questions: [
            { type: "choice", prompt: "Bentuk past tense dari 'play'?", options: ["plaied", "played", "playing", "plays"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: 'I ___ (study) English last night.'", answer: "studied", hint: "Regular verb + -ed" },
            { type: "choice", prompt: "Past tense dari 'watch'?", options: ["watched", "watch", "watching", "watches"], correct: 0 },
            { type: "fill", prompt: "Lengkapi: 'She ___ (cook) dinner yesterday.'", answer: "cooked", hint: "Regular verb + -ed" },
            { type: "choice", prompt: "Kata waktu yang sering dipakai dengan Simple Past:", options: ["tomorrow", "yesterday", "now", "soon"], correct: 1 },
          ]
        },
        {
          id: 8,
          icon: "🔀",
          title: "Irregular Verbs",
          questions: [
            { type: "choice", prompt: "Past tense dari 'go'?", options: ["goed", "went", "gone", "going"], correct: 1 },
            { type: "choice", prompt: "Past tense dari 'eat'?", options: ["eated", "ate", "eaten", "eating"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: 'I ___ (write) a letter last week.'", answer: "wrote", hint: "Irregular: write → ?" },
            { type: "fill", prompt: "Lengkapi: 'She ___ (buy) a new bag yesterday.'", answer: "bought", hint: "Irregular: buy → ?" },
            { type: "choice", prompt: "Past tense dari 'see'?", options: ["seed", "saw", "seen", "seeing"], correct: 1 },
          ]
        },
        {
          id: 9,
          icon: "❓",
          title: "Negative & Interrogative",
          questions: [
            { type: "choice", prompt: "Bentuk negatif Simple Past yang benar:", options: ["I not went", "I didn't went", "I didn't go", "I don't go"], correct: 2 },
            { type: "fill", prompt: "Lengkapi: 'She ___ (not/come) to the party.'", answer: "didn't come", hint: "didn't + base verb" },
            { type: "choice", prompt: "Pertanyaan Simple Past yang benar:", options: ["Did you went?", "Did you go?", "Do you went?", "Were you go?"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: '___ you see the movie?' (pertanyaan past)", answer: "Did", hint: "Auxiliary untuk past tense" },
            { type: "choice", prompt: "Jawaban singkat untuk 'Did she study?':", options: ["Yes, she did", "Yes, she does", "Yes, she do", "Yes, she was"], correct: 0 },
          ]
        },
        {
          id: 10,
          icon: "📖",
          title: "Past Tense Practice",
          questions: [
            { type: "fill", prompt: "Lengkapi: 'They ___ (visit) Bali last holiday.'", answer: "visited", hint: "Regular verb" },
            { type: "fill", prompt: "Lengkapi: 'He ___ (drink) milk this morning.'", answer: "drank", hint: "Irregular: drink → ?" },
            { type: "choice", prompt: "'I was happy yesterday' menggunakan?", options: ["Simple Present", "Simple Past (to be)", "Present Continuous", "Future"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: 'We ___ (be) at the cinema last night.'", answer: "were", hint: "To be past untuk 'we'" },
            { type: "choice", prompt: "Past tense dari 'teach'?", options: ["teached", "taught", "teaching", "teachs"], correct: 1 },
          ]
        }
      ]
    },
    {
      title: "Procedure Text",
      subtitle: "Teks prosedur & instruksi",
      color: "#58cc02",
      lessons: [
        {
          id: 11,
          icon: "📋",
          title: "Structure",
          questions: [
            { type: "choice", prompt: "Tujuan Procedure Text adalah?", options: ["Menghibur pembaca", "Menjelaskan cara membuat/melakukan sesuatu", "Menceritakan pengalaman", "Mendeskripsikan objek"], correct: 1 },
            { type: "choice", prompt: "Struktur Procedure Text:", options: ["Orientation - Complication - Resolution", "Goal - Materials - Steps", "Thesis - Arguments - Conclusion", "Identification - Description"], correct: 1 },
            { type: "choice", prompt: "Bagian 'Goal' berisi?", options: ["Langkah-langkah", "Tujuan membuat sesuatu", "Bahan-bahan", "Kesimpulan"], correct: 1 },
            { type: "choice", prompt: "Kata penghubung yang sering dipakai di Procedure Text:", options: ["Once upon a time", "First, then, finally", "In my opinion", "Because, so"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: '___, cut the onions into small pieces.' (langkah pertama)", answer: "First", hint: "Kata urutan awal" },
          ]
        },
        {
          id: 12,
          icon: "🍳",
          title: "Recipe Text",
          questions: [
            { type: "choice", prompt: "'Add the sugar and stir well' artinya?", options: ["Buang gula dan aduk", "Tambahkan gula dan aduk rata", "Panaskan gula", "Potong gula"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: '___ the water until it boils.' (panaskan)", answer: "Boil", hint: "Kata kerja = merebus" },
            { type: "choice", prompt: "'Serve while hot' artinya?", options: ["Simpan saat panas", "Sajikan saat panas", "Buang saat panas", "Masak saat panas"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: '___ the flour into the bowl.' (tuangkan)", answer: "Pour", hint: "Kata kerja = menuangkan" },
            { type: "choice", prompt: "Kata 'stir' dalam resep berarti?", options: ["Memotong", "Mengaduk", "Memanggang", "Merebus"], correct: 1 },
          ]
        },
        {
          id: 13,
          icon: "🔧",
          title: "Manual & Tutorial",
          questions: [
            { type: "choice", prompt: "Procedure text 'How to use a blender' termasuk jenis?", options: ["Recipe", "Manual/Tutorial", "Tips", "Health procedure"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: '___ the plug into the socket.' (colokkan)", answer: "Insert", hint: "Kata kerja = memasukkan" },
            { type: "choice", prompt: "'Press the power button' artinya?", options: ["Cabut tombol power", "Tekan tombol power", "Putar tombol power", "Lepas tombol power"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: '___ sure the device is turned off.' (pastikan)", answer: "Make", hint: "Make + sure" },
            { type: "choice", prompt: "Kata 'finally' dalam procedure text menunjukkan?", options: ["Langkah pertama", "Langkah terakhir", "Bahan", "Tujuan"], correct: 1 },
          ]
        }
      ]
    },
    {
      title: "Narrative Text",
      subtitle: "Teks naratif & cerita",
      color: "#ff4b4b",
      lessons: [
        {
          id: 14,
          icon: "📚",
          title: "Structure",
          questions: [
            { type: "choice", prompt: "Struktur Narrative Text:", options: ["Goal - Steps - Conclusion", "Orientation - Complication - Resolution", "Thesis - Arguments", "Identification - Description"], correct: 1 },
            { type: "choice", prompt: "Bagian 'Orientation' berisi?", options: ["Penyelesaian masalah", "Pengenalan tokoh & latar", "Konflik cerita", "Pesan moral"], correct: 1 },
            { type: "choice", prompt: "'Complication' dalam narrative text adalah?", options: ["Pengenalan tokoh", "Konflik/masalah muncul", "Akhir cerita", "Latar tempat"], correct: 1 },
            { type: "choice", prompt: "Tense yang digunakan dalam Narrative Text:", options: ["Simple Present", "Simple Past", "Future Tense", "Present Continuous"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: '___ upon a time, there was a princess.' (pembuka dongeng)", answer: "Once", hint: "Once ___ a time" },
          ]
        },
        {
          id: 15,
          icon: "🧚",
          title: "Fairy Tale",
          questions: [
            { type: "choice", prompt: "'The princess lived in a castle' termasuk bagian?", options: ["Complication", "Resolution", "Orientation", "Coda"], correct: 2 },
            { type: "choice", prompt: "'Finally, they lived happily ever after' adalah?", options: ["Orientation", "Complication", "Resolution", "Title"], correct: 2 },
            { type: "fill", prompt: "Lengkapi: 'The wicked witch ___ the princess.' (menculik, past tense)", answer: "kidnapped", hint: "Past tense dari kidnap" },
            { type: "choice", prompt: "Kata 'suddenly' dalam cerita menunjukkan?", options: ["Peristiwa biasa", "Peristiwa tak terduga", "Akhir cerita", "Pengenalan"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: 'The prince ___ the dragon with his sword.' (kalahkan)", answer: "defeated", hint: "Past tense = mengalahkan" },
          ]
        },
        {
          id: 16,
          icon: "🎭",
          title: "Legend & Fable",
          questions: [
            { type: "choice", prompt: "Legend (legenda) biasanya menceritakan?", options: ["Hewan yang bisa bicara", "Asal-usul suatu tempat", "Ilmu pengetahuan", "Cara membuat sesuatu"], correct: 1 },
            { type: "choice", prompt: "Fable (fabel) cirinya adalah?", options: ["Tokohnya manusia", "Tokohnya hewan dengan pesan moral", "Tokohnya dewa-dewi", "Tokohnya robot"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: 'The story teaches us to be ___.' (jujur)", answer: "honest", hint: "Adjective = jujur" },
            { type: "choice", prompt: "'Moral value' dalam narrative text adalah?", options: ["Latar cerita", "Pesan moral", "Tokoh utama", "Konflik"], correct: 1 },
            { type: "choice", prompt: "Contoh legenda Indonesia:", options: ["Cinderella", "Malin Kundang", "Snow White", "Pinocchio"], correct: 1 },
          ]
        }
      ]
    },
    {
      title: "Wish & Hope",
      subtitle: "Harapan & keinginan",
      color: "#ffc800",
      lessons: [
        {
          id: 17,
          icon: "⭐",
          title: "Wish Sentences",
          questions: [
            { type: "choice", prompt: "'I wish I were rich' menggunakan?", options: ["Present tense", "Past subjunctive (were)", "Future tense", "Past perfect"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: 'I wish I ___ a bird.' (menjadi, unreal present)", answer: "were", hint: "Subjunctive untuk wish" },
            { type: "choice", prompt: "'I wish I had studied harder' menyatakan?", options: ["Harapan masa depan", "Penyesalan masa lalu", "Fakta saat ini", "Perintah"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: 'I wish I ___ more time.' (punya, sekarang)", answer: "had", hint: "Past tense untuk wish" },
            { type: "choice", prompt: "Struktur 'wish' untuk masa lalu:", options: ["wish + V1", "wish + V2", "wish + had + V3", "wish + will"], correct: 2 },
          ]
        },
        {
          id: 18,
          icon: "🌈",
          title: "Hope vs Wish",
          questions: [
            { type: "choice", prompt: "'Hope' digunakan untuk?", options: ["Hal yang mustahil", "Hal yang mungkin terjadi", "Penyesalan", "Perintah"], correct: 1 },
            { type: "choice", prompt: "'I hope it rains tomorrow' menggunakan?", options: ["Past tense", "Present tense untuk masa depan", "Past perfect", "Subjunctive"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: 'I hope she ___ well.' (merasa, sekarang)", answer: "feels", hint: "Present tense setelah hope" },
            { type: "choice", prompt: "Perbedaan 'wish' dan 'hope':", options: ["Sama persis", "Wish = unreal, Hope = possible", "Wish = masa depan, Hope = masa lalu", "Tidak ada perbedaan"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: 'I wish I ___ speak Japanese.' (bisa, sekarang)", answer: "could", hint: "Modal past untuk wish" },
          ]
        },
        {
          id: 19,
          icon: "💭",
          title: "Practice",
          questions: [
            { type: "choice", prompt: "'I wish I could fly' berarti?", options: ["Saya bisa terbang", "Saya berharap bisa terbang (tapi tidak)", "Saya akan terbang", "Saya terbang"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: 'I hope you ___ the exam.' (lulus, masa depan)", answer: "pass", hint: "Present tense setelah hope" },
            { type: "choice", prompt: "'I wish I hadn't eaten too much' menyatakan?", options: ["Harapan masa depan", "Penyesalan masa lalu", "Fakta sekarang", "Perintah"], correct: 1 },
            { type: "fill", prompt: "Lengkapi: 'I wish they ___ here with us.' (ada, sekarang)", answer: "were", hint: "Subjunctive 'be' untuk wish" },
            { type: "choice", prompt: "Kalimat yang MENYATAKAN HOPE:", options: ["I wish I were taller", "I hope you get the job", "I wish I had a car", "I wish I could swim"], correct: 1 },
          ]
        }
      ]
    }
  ]
};

const CLASSES = ["9A", "9B", "9C", "9D", "9E"];
const SCHOOL_NAME = "SMPN 3 SOREANG";

// ============ STATE ============
let state = {
  screen: "welcome",
  selectedClass: null,
  xp: 0,
  gems: 50,
  hearts: 5,
  streak: 1,
  completedLessons: [],
  currentLesson: null,
  currentQuestion: 0,
  selectedAnswer: null,
  answered: false,
  lessonCorrect: 0,
  lessonTotal: 0,
};

// Load class-specific state
function loadClassState(classId) {
  const saved = localStorage.getItem(`lingoKelas9_${classId}`);
  if (saved) {
    try {
      const parsed = JSON.parse(saved);
      state.selectedClass = classId;
      state.xp = parsed.xp || 0;
      state.gems = parsed.gems || 50;
      state.hearts = parsed.hearts || 5;
      state.streak = parsed.streak || 1;
      state.completedLessons = parsed.completedLessons || [];
    } catch(e) {}
  } else {
    state.selectedClass = classId;
    state.xp = 0;
    state.gems = 50;
    state.hearts = 5;
    state.streak = 1;
    state.completedLessons = [];
  }
}

function saveState() {
  if (!state.selectedClass) return;
  const toSave = {
    xp: state.xp,
    gems: state.gems,
    hearts: state.hearts,
    streak: state.streak,
    completedLessons: state.completedLessons,
  };
  localStorage.setItem(`lingoKelas9_${state.selectedClass}`, JSON.stringify(toSave));
}

function getAllClassStats() {
  const stats = {};
  CLASSES.forEach(c => {
    const saved = localStorage.getItem(`lingoKelas9_${c}`);
    if (saved) {
      try {
        const parsed = JSON.parse(saved);
        stats[c] = {
          xp: parsed.xp || 0,
          completed: (parsed.completedLessons || []).length
        };
      } catch(e) {
        stats[c] = { xp: 0, completed: 0 };
      }
    } else {
      stats[c] = { xp: 0, completed: 0 };
    }
  });
  return stats;
}

// ============ RENDER ============
function render() {
  const app = document.getElementById("app");
  if (state.screen === "welcome") app.innerHTML = renderWelcome();
  else if (state.screen === "home") app.innerHTML = renderHome();
  else if (state.screen === "lesson") app.innerHTML = renderLesson();
  else if (state.screen === "complete") app.innerHTML = renderComplete();
  attachEvents();
}

function renderWelcome() {
  const stats = getAllClassStats();
  
  return `
    <div class="min-h-screen flex flex-col items-center justify-center px-4 py-8">
      <div class="text-center mb-8 fade-in">
        <div class="school-badge w-24 h-24 rounded-full mx-auto mb-4 flex items-center justify-center text-5xl">
          🏫
        </div>
        <h1 class="text-3xl md:text-4xl font-bold mb-2">${SCHOOL_NAME}</h1>
        <div class="inline-block bg-[#1b2b32] border-2 border-[#1cb0f6] rounded-full px-4 py-1 mb-3">
          <span class="text-[#1cb0f6] font-bold">English Learning App</span>
        </div>
        <p class="text-gray-400">Selamat datang! Pilih kelasmu untuk mulai belajar 📚</p>
      </div>
      
      <div class="w-full max-w-2xl mb-8 fade-in">
        <h2 class="text-xl font-bold mb-4 text-center">Pilih Kelas Kamu</h2>
        <div class="grid grid-cols-2 md:grid-cols-3 gap-4">
          ${CLASSES.map(c => {
            const s = stats[c];
            const totalLessons = courseData.units.reduce((sum, u) => sum + u.lessons.length, 0);
            const progress = Math.round((s.completed / totalLessons) * 100);
            return `
              <div class="class-card text-center" data-class="${c}">
                <div class="text-4xl mb-2">🎓</div>
                <div class="font-bold text-xl mb-1">Kelas ${c}</div>
                <div class="text-xs text-gray-400 mb-3">${s.completed}/${totalLessons} lesson</div>
                <div class="h-2 bg-[#37464f] rounded-full overflow-hidden mb-1">
                  <div class="h-full bg-[#58cc02] rounded-full" style="width: ${progress}%"></div>
                </div>
                <div class="text-xs text-[#ffc800]">⚡ ${s.xp} XP</div>
              </div>
            `;
          }).join('')}
        </div>
      </div>
      
      <div class="text-center text-xs text-gray-500 fade-in">
        <p>Materi Kelas 9: Procedure Text • Narrative Text • Congratulation</p>
        <p>Hope • Imperative • Simple Past Tense • Wish & Hope</p>
      </div>
    </div>
  `;
}

function renderHeader() {
  return `
    <div class="sticky top-0 z-40 bg-[#131f24] border-b border-[#37464f]">
      <div class="max-w-2xl mx-auto px-4 py-3 flex items-center justify-between">
        <button id="homeBtn" class="flex items-center gap-2 bg-[#1b2b32] border-2 border-[#1cb0f6] rounded-full px-3 py-1 hover:bg-[#243a44] transition">
          <span class="text-sm">🏫</span>
          <span class="font-bold text-[#1cb0f6] text-sm">Kelas ${state.selectedClass}</span>
        </button>
        <div class="flex items-center gap-3">
          <div class="flex items-center gap-1">
            <span class="text-xl flame">🔥</span>
            <span class="font-bold text-[#ff9600] text-sm">${state.streak}</span>
          </div>
          <div class="flex items-center gap-1">
            <span class="text-xl gem">💎</span>
            <span class="font-bold text-[#1cb0f6] text-sm">${state.gems}</span>
          </div>
          <div class="flex items-center gap-1">
            <span class="text-xl heart">❤️</span>
            <span class="font-bold text-[#ff4b4b] text-sm">${state.hearts}</span>
          </div>
        </div>
      </div>
    </div>
  `;
}

function renderHome() {
  let lessonsHtml = "";
  let lessonIndex = 0;
  
  courseData.units.forEach((unit, uIdx) => {
    lessonsHtml += `
      <div class="mb-10 fade-in">
        <div class="bg-[#1b2b32] border-2 rounded-2xl p-5 mb-8" style="border-color: ${unit.color}40;">
          <div class="flex items-center gap-3">
            <div class="w-12 h-12 rounded-xl flex items-center justify-center text-2xl" style="background: ${unit.color};">
              📚
            </div>
            <div>
              <div class="font-bold text-lg">Unit ${uIdx + 1}: ${unit.title}</div>
              <div class="text-sm text-gray-400">${unit.subtitle}</div>
            </div>
          </div>
        </div>
        <div class="flex flex-col items-center gap-6">
    `;
    
    unit.lessons.forEach((lesson, lIdx) => {
      const isCompleted = state.completedLessons.includes(lesson.id);
      const prevCompleted = lIdx === 0 
        ? (uIdx === 0 || courseData.units[uIdx-1].lessons.every(l => state.completedLessons.includes(l.id)))
        : state.completedLessons.includes(unit.lessons[lIdx-1].id);
      const isAvailable = !isCompleted && prevCompleted;
      const statusClass = isCompleted ? "completed" : (isAvailable ? "available" : "locked");
      
      const offsets = [0, -60, -80, -60, 0, 60, 80, 60];
      const offset = offsets[lessonIndex % 8];
      
      lessonsHtml += `
        <div style="margin-left: ${offset}px;" class="flex flex-col items-center">
          <div class="lesson-node ${statusClass}" data-lesson="${lesson.id}" data-available="${isAvailable || isCompleted}">
            <span class="text-3xl">${isCompleted ? "⭐" : lesson.icon}</span>
          </div>
          <div class="mt-2 text-xs text-gray-400 text-center">${lesson.title}</div>
          ${isCompleted ? '<div class="text-[10px] text-[#ffc800]">✓ Selesai</div>' : (isAvailable ? '<div class="text-[10px] text-[#58cc02]">▶ Mulai</div>' : '<div class="text-[10px]">🔒</div>')}
        </div>
      `;
      lessonIndex++;
    });
    
    lessonsHtml += `</div></div>`;
  });
  
  const totalLessons = courseData.units.reduce((sum, u) => sum + u.lessons.length, 0);
  const completedCount = state.completedLessons.length;
  const progressPercent = Math.round((completedCount / totalLessons) * 100);
  
  return `
    ${renderHeader()}
    <div class="max-w-2xl mx-auto px-4 py-6">
      <div class="text-center mb-6 fade-in">
        <div class="inline-block bg-[#1b2b32] border-2 border-[#1cb0f6] rounded-full px-4 py-2 mb-3">
          <span class="text-[#1cb0f6] font-bold">🏫 ${SCHOOL_NAME} • Kelas ${state.selectedClass}</span>
        </div>
        <h1 class="text-2xl md:text-3xl font-bold mb-2">English Kelas 9 🎓</h1>
        <p class="text-gray-400 mb-3">XP Total: <span class="text-[#58cc02] font-bold">${state.xp}</span></p>
        <div class="bg-[#1b2b32] border-2 border-[#37464f] rounded-2xl p-4">
          <div class="flex justify-between text-sm mb-2">
            <span class="text-gray-400">Progress Materi</span>
            <span class="text-[#58cc02] font-bold">${completedCount}/${totalLessons}</span>
          </div>
          <div class="h-3 bg-[#37464f] rounded-full overflow-hidden">
            <div class="h-full bg-[#58cc02] rounded-full transition-all" style="width: ${progressPercent}%"></div>
          </div>
        </div>
      </div>
      ${lessonsHtml}
      <div class="h-20"></div>
    </div>
  `;
}

function renderLesson() {
  const lesson = state.currentLesson;
  if (!lesson) return "";
  
  const q = lesson.questions[state.currentQuestion];
  const progress = (state.currentQuestion / lesson.questions.length) * 100;
  
  let questionHtml = "";
  
  if (q.type === "choice") {
    questionHtml = `
      <div class="mb-6">
        <h2 class="text-xl md:text-2xl font-bold mb-2">${q.prompt}</h2>
        <p class="text-gray-400 text-sm">Pilih jawaban yang benar:</p>
      </div>
      <div class="grid grid-cols-1 gap-3">
        ${q.options.map((opt, i) => {
          let extraClass = '';
          if (state.answered) {
            if (i === q.correct) extraClass = 'correct';
            else if (state.selectedAnswer === i) extraClass = 'wrong';
          } else if (state.selectedAnswer === i) {
            extraClass = 'selected';
          }
          return `
            <button class="option-btn rounded-2xl p-4 text-left font-semibold ${extraClass}" data-option="${i}" ${state.answered ? 'disabled' : ''}>
              <span class="inline-block w-8 h-8 rounded-lg border-2 border-current mr-3 text-center leading-6">${String.fromCharCode(65+i)}</span>
              ${opt}
            </button>
          `;
        }).join('')}
      </div>
    `;
  } else if (q.type === "fill") {
    const inputVal = state.selectedAnswer && typeof state.selectedAnswer === 'string' ? state.selectedAnswer : '';
    const borderColor = state.answered 
      ? (state.selectedAnswer === true ? '#58cc02' : '#ff4b4b') 
      : '#37464f';
    questionHtml = `
      <div class="mb-6">
        <h2 class="text-xl md:text-2xl font-bold mb-2">${q.prompt}</h2>
        ${q.hint ? `<p class="text-gray-400 text-sm mb-3">💡 Hint: ${q.hint}</p>` : ''}
      </div>
      <input type="text" id="fillInput" class="w-full bg-[#1b2b32] border-2 rounded-2xl p-4 text-lg font-semibold focus:outline-none" style="border-color: ${borderColor};" placeholder="Ketik jawaban..." value="${inputVal}" ${state.answered ? 'disabled' : ''}>
      ${state.answered && state.selectedAnswer !== true ? `
        <div class="mt-3 text-sm text-gray-400">
          Jawaban yang benar: <span class="text-[#58cc02] font-semibold">${q.answer}</span>
        </div>
      ` : ''}
    `;
  }
  
  const isCorrect = state.answered && state.selectedAnswer === true;
  
  return `
    <div class="min-h-screen flex flex-col">
      <div class="sticky top-0 z-40 bg-[#131f24] border-b border-[#37464f] px-4 py-3">
        <div class="max-w-2xl mx-auto flex items-center gap-4">
          <button id="closeBtn" class="text-2xl text-gray-400 hover:text-white">✕</button>
          <div class="flex-1 h-4 bg-[#37464f] rounded-full overflow-hidden">
            <div class="progress-fill h-full rounded-full" style="width: ${progress}%"></div>
          </div>
          <div class="flex items-center gap-1">
            <span class="text-xl heart">❤️</span>
            <span class="font-bold text-[#ff4b4b]">${state.hearts}</span>
          </div>
        </div>
      </div>
      
      <div class="flex-1 max-w-2xl mx-auto w-full px-4 py-6 fade-in" key="${state.currentQuestion}">
        <div class="text-xs text-[#1cb0f6] font-bold mb-1">🏫 ${SCHOOL_NAME} • Kelas ${state.selectedClass}</div>
        <div class="text-sm text-gray-400 mb-1">${lesson.title}</div>
        <div class="text-xs text-gray-500 mb-4">
          Pertanyaan ${state.currentQuestion + 1} dari ${lesson.questions.length}
        </div>
        ${questionHtml}
      </div>
      
      ${state.answered ? `
        <div class="sticky bottom-0 slide-up ${isCorrect ? 'bg-[#1c4d2b] border-t-2 border-[#58cc02]' : 'bg-[#4d2b1c] border-t-2 border-[#ff4b4b]'}">
          <div class="max-w-2xl mx-auto px-4 py-5 flex items-center justify-between gap-3">
            <div class="flex-1">
              <div class="font-bold text-lg ${isCorrect ? 'text-[#89e219]' : 'text-[#ff8787]'}">
                ${isCorrect ? '✓ Benar! +10 XP' : '✗ Kurang tepat'}
              </div>
              ${!isCorrect ? `<div class="text-xs text-[#ff8787] mt-1">-1 ❤️</div>` : ''}
            </div>
            <button id="continueBtn" class="btn-primary text-white font-bold px-6 py-3 rounded-2xl uppercase tracking-wide text-sm whitespace-nowrap">
              Lanjut
            </button>
          </div>
        </div>
      ` : `
        <div class="sticky bottom-0 bg-[#131f24] border-t border-[#37464f]">
          <div class="max-w-2xl mx-auto px-4 py-4">
            <button id="checkBtn" class="btn-primary w-full text-white font-bold py-4 rounded-2xl uppercase tracking-wide text-lg disabled:opacity-50 disabled:cursor-not-allowed" ${state.selectedAnswer === null || state.selectedAnswer === '' ? 'disabled' : ''}>
              Periksa
            </button>
          </div>
        </div>
      `}
    </div>
  `;
}

function renderComplete() {
  const xpEarned = state.lessonCorrect * 10;
  const gemsEarned = 5;
  const accuracy = state.lessonTotal > 0 ? Math.round((state.lessonCorrect / state.lessonTotal) * 100) : 0;
  return `
    <div class="min-h-screen flex flex-col items-center justify-center px-4 py-8">
      <div class="text-xs text-[#1cb0f6] font-bold mb-4">🏫 ${SCHOOL_NAME} • Kelas ${state.selectedClass}</div>
      <div class="text-center bounce-in">
        <div class="text-8xl mb-4">🎉</div>
        <h1 class="text-4xl font-bold mb-2 text-[#ffc800]">Pelajaran Selesai!</h1>
        <p class="text-gray-400 mb-8">Kerja bagus! Terus berlatih ya!</p>
      </div>
      
      <div class="w-full max-w-md space-y-3 mb-8 fade-in">
        <div class="bg-[#1b2b32] border-2 border-[#37464f] rounded-2xl p-4 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <div class="text-3xl">⚡</div>
            <div>
              <div class="text-sm text-gray-400">Total XP</div>
              <div class="font-bold text-xl text-[#ffc800]">+${xpEarned} XP</div>
            </div>
          </div>
        </div>
        <div class="bg-[#1b2b32] border-2 border-[#37464f] rounded-2xl p-4 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <div class="text-3xl">💎</div>
            <div>
              <div class="text-sm text-gray-400">Gems</div>
              <div class="font-bold text-xl text-[#1cb0f6]">+${gemsEarned}</div>
            </div>
          </div>
        </div>
        <div class="bg-[#1b2b32] border-2 border-[#37464f] rounded-2xl p-4 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <div class="text-3xl">🎯</div>
            <div>
              <div class="text-sm text-gray-400">Akurasi</div>
              <div class="font-bold text-xl">${accuracy}%</div>
            </div>
          </div>
        </div>
      </div>
      
      <button id="continueHomeBtn" class="btn-primary text-white font-bold px-12 py-4 rounded-2xl uppercase tracking-wide text-lg w-full max-w-md">
        Lanjutkan
      </button>
    </div>
  `;
}

// ============ EVENTS ============
function attachEvents() {
  // Welcome - class cards
  document.querySelectorAll(".class-card").forEach(card => {
    card.addEventListener("click", () => {
      const classId = card.dataset.class;
      loadClassState(classId);
      state.screen = "home";
      render();
    });
  });
  
  // Home button (back to welcome)
  const homeBtn = document.getElementById("homeBtn");
  if (homeBtn) {
    homeBtn.addEventListener("click", () => {
      state.screen = "welcome";
      state.currentLesson = null;
      state.selectedClass = null;
      render();
    });
  }
  
  // Lesson nodes
  document.querySelectorAll(".lesson-node").forEach(node => {
    node.addEventListener("click", () => {
      if (node.dataset.available !== "true") return;
      const lessonId = parseInt(node.dataset.lesson);
      startLesson(lessonId);
    });
  });
  
  // Option buttons
  document.querySelectorAll(".option-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      if (state.answered) return;
      state.selectedAnswer = parseInt(btn.dataset.option);
      render();
    });
  });
  
  // Fill input
  const fillInput = document.getElementById("fillInput");
  if (fillInput && !state.answered) {
    fillInput.addEventListener("input", (e) => {
      state.selectedAnswer = e.target.value;
      const checkBtn = document.getElementById("checkBtn");
      if (checkBtn) checkBtn.disabled = !e.target.value.trim();
    });
    fillInput.addEventListener("keypress", (e) => {
      if (e.key === "Enter") {
        const checkBtn = document.getElementById("checkBtn");
        if (checkBtn && !checkBtn.disabled) checkAnswer();
      }
    });
    setTimeout(() => fillInput.focus(), 100);
  }
  
  const checkBtn = document.getElementById("checkBtn");
  if (checkBtn) checkBtn.addEventListener("click", checkAnswer);
  
  const continueBtn = document.getElementById("continueBtn");
  if (continueBtn) continueBtn.addEventListener("click", nextQuestion);
  
  const closeBtn = document.getElementById("closeBtn");
  if (closeBtn) {
    closeBtn.addEventListener("click", () => {
      state.screen = "home";
      state.currentLesson = null;
      render();
    });
  }
  
  const continueHomeBtn = document.getElementById("continueHomeBtn");
  if (continueHomeBtn) {
    continueHomeBtn.addEventListener("click", () => {
      state.screen = "home";
      state.currentLesson = null;
      render();
    });
  }
}

function findLesson(id) {
  for (const unit of courseData.units) {
    for (const lesson of unit.lessons) {
      if (lesson.id === id) return lesson;
    }
  }
  return null;
}

function startLesson(id) {
  if (state.hearts <= 0) {
    alert("❤️ Hatimu habis! Hati direset menjadi 5.");
    state.hearts = 5;
    saveState();
  }
  const lesson = findLesson(id);
  if (!lesson) return;
  state.currentLesson = lesson;
  state.currentQuestion = 0;
  state.selectedAnswer = null;
  state.answered = false;
  state.lessonCorrect = 0;
  state.lessonTotal = lesson.questions.length;
  state.screen = "lesson";
  render();
}

function checkAnswer() {
  const q = state.currentLesson.questions[state.currentQuestion];
  let correct = false;
  
  if (q.type === "choice") {
    correct = state.selectedAnswer === q.correct;
  } else if (q.type === "fill") {
    const userAnswer = (state.selectedAnswer || "").trim().toLowerCase();
    const expected = q.answer.toLowerCase();
    correct = userAnswer === expected;
  }
  
  state.selectedAnswer = correct;
  state.answered = true;
  if (correct) {
    state.lessonCorrect++;
  } else {
    state.hearts = Math.max(0, state.hearts - 1);
  }
  saveState();
  render();
}

function nextQuestion() {
  const lesson = state.currentLesson;
  if (state.currentQuestion < lesson.questions.length - 1) {
    state.currentQuestion++;
    state.selectedAnswer = null;
    state.answered = false;
    render();
  } else {
    if (!state.completedLessons.includes(lesson.id)) {
      state.completedLessons.push(lesson.id);
    }
    state.xp += state.lessonCorrect * 10;
    state.gems += 5;
    state.screen = "complete";
    saveState();
    render();
  }
}

render();
</script>

</body>
</html>
</html>
"""

components.html(html_code, height=1000, scrolling=True)
