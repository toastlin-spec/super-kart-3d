// opacity：補上 Tailwind 預設沒有的透明度級距（例如 bg-stone-900/92），否則這些底色不會產生
module.exports = {
  content: ['./build/game.src.html'],
  theme: { extend: { opacity: { 78: '0.78', 88: '0.88', 92: '0.92' } } },
  plugins: []
};
