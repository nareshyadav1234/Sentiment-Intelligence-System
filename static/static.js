// Interactive UI Elements
document.querySelector('form').addEventListener('submit', function() {
    const btn = document.querySelector('button');
    btn.innerHTML = "🤖 AI is Thinking...";
    btn.style.opacity = "0.7";
});

console.log("Sentiment Intelligence System: Active");