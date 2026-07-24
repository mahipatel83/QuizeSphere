document.addEventListener("DOMContentLoaded", function () {

    // ✅ get duration safely from window
    let timeLeft = window.quizDuration || 300;

    const timerDisplay = document.getElementById("timer");
    const quizForm = document.getElementById("quizForm");

    if (!timerDisplay || !quizForm) {
        console.error("Timer elements not found");
        return;
    }

    function updateTimer() {
        let minutes = Math.floor(timeLeft / 60);
        let seconds = timeLeft % 60;

        seconds = seconds < 10 ? "0" + seconds : seconds;

        timerDisplay.innerHTML = `Time Left: ${minutes}:${seconds}`;

        if (timeLeft <= 0) {
            clearInterval(timerInterval);
            alert("⏰ Time's up! Quiz auto-submitted.");
            quizForm.submit();
            return;
        }

        timeLeft--;
    }

    const timerInterval = setInterval(updateTimer, 1000);
    updateTimer();
});
