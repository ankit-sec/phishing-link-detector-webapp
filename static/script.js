let history = [];

function checkURL() {
    let url = document.getElementById("urlInput").value.trim();
    if (!url) { alert("Please enter a URL!"); return; }

    fetch("/check_url", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url: url })
    })
    .then(res => res.json())
    .then(data => {
        const resultDiv = document.getElementById("result");
        const probBar = document.getElementById("probBar");
        const copyBtn = document.getElementById("copyBtn");

        resultDiv.innerText = `${data.risk} (${data.probability}%)`;
        resultDiv.style.opacity = 1;

        probBar.style.width = `${data.probability}%`;

        if (data.risk === "Safe") probBar.style.background = "green";
        else if (data.risk === "Suspicious") probBar.style.background = "orange";
        else probBar.style.background = "red";

        // Show copy button
        copyBtn.style.display = "inline-block";

        // Update history (max 5)
        history.unshift(`${data.url} - ${data.risk} (${data.probability}%)`);
        if(history.length > 5) history.pop();
        updateHistory();
    });
}

function updateHistory() {
    const historyList = document.getElementById("historyList");
    historyList.innerHTML = "";
    history.forEach(item => {
        const li = document.createElement("li");
        li.textContent = item;
        historyList.appendChild(li);
    });
}

function copyResult() {
    if(history.length === 0) return;
    navigator.clipboard.writeText(history[0]);
    alert("Result copied!");
}
