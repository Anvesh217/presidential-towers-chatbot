async function performSearch() {
    const query = document.getElementById("queryInput").value;
    const resultsDiv = document.getElementById("results");

    resultsDiv.innerHTML = "<p>Searching...</p>";

    // const response = await fetch(`http://127.0.0.1:8000/search?query=${encodeURIComponent(query)}&top_k=5`);
    const response = await fetch(`http://98.95.226.232:8000/search?query=${encodeURIComponent(query)}&top_k=5`);
    const data = await response.json();

    resultsDiv.innerHTML = "";

    data.results.forEach(item => {
        const card = document.createElement("div");
        card.className = "card";
        card.innerHTML = `
            <h3>${item.user}</h3>
            <p>${item.message}</p>
            <span>${item.timestamp}</span>
        `;
        resultsDiv.appendChild(card);
    });
}
