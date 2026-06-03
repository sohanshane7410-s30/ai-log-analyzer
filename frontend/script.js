async function loadDashboard() {

    const dash = await fetch("http://127.0.0.1:8000/dashboard");
    const dashData = await dash.json();

    document.getElementById("total").innerText = dashData.total;
    document.getElementById("sev1").innerText = dashData.sev1_critical;
    document.getElementById("sev2").innerText = dashData.sev2_high;
    document.getElementById("sev3").innerText = dashData.sev3_low;

    const res = await fetch("http://127.0.0.1:8000/incidents");
    const data = await res.json();

    const container = document.getElementById("incidents");
    container.innerHTML = "";

    data.incidents.forEach(i => {

        let color = "sev3";
        if (i.severity.includes("SEV-1")) color = "sev1";
        else if (i.severity.includes("SEV-2")) color = "sev2";

        container.innerHTML += `
            <div class="incident">
                <span class="badge ${color}">${i.severity}</span>
                <p><b>${i.summary}</b></p>
                <small>${i.root_cause}</small>
            </div>
        `;
    });
}

loadDashboard();
setInterval(loadDashboard, 5000);