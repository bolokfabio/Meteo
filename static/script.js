
// =========================
// 🔵 INSERIMENTO (GET + POST)
// =========================
async function inserisci() {

    const citta = document.getElementById("citta").value;
    const temperatura = document.getElementById("temperatura").value;

    // POST
    await fetch("/meteo", {
        method: "POST",
        headers: {
            "Content-Type": "application/x-www-form-urlencoded"
        },
        body: `citta=${citta}&temperatura=${temperatura}`
    });

    document.getElementById("out").innerText =
        "Dati inseriti per: " + citta;
}


// =========================
// 🔵 ANALISI METEO
// =========================
async function analisi() {

    await fetch("/analisi", { method: "POST" });

    const res = await fetch("/analisi");
    const data = await res.json();

    document.getElementById("out").innerText =
        "Stato meteo: " + data.stato;
}


// =========================
// 🔵 CITTA' CRITICHE
// =========================
async function critiche() {

    await fetch("/critiche", { method: "POST" });

    const res = await fetch("/critiche");
    const data = await res.json();

    let text = "";

    data.forEach(c => {
        text += c.citta + " - " + c.temperatura + "°C\n";
    });

    document.getElementById("out").innerText = text;
}