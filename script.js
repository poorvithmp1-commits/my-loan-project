let approvedCount = 0;
let rejectedCount = 0;
let resultChart;
let incomeLoanChart;

function predict() {
    const income = document.getElementById("income").value;
    const loan = document.getElementById("loan").value;
    const credit = document.getElementById("credit").value;

    fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            income: Number(income),
            loan: Number(loan),
            credit: Number(credit)
        })
    })
    .then(response => response.json())
    .then(data => {
        alert(data.result);

        if (data.result.includes("Approved")) {
            approvedCount++;
        } else {
            rejectedCount++;
        }

        drawResultChart();
        drawIncomeLoanChart(income, loan);
    })
    .catch(error => {
        alert("Backend not connected ❌");
        console.error(error);
    });
}

function drawResultChart() {
    const ctx = document.getElementById("resultChart").getContext("2d");

    if (resultChart) resultChart.destroy();

    resultChart = new Chart(ctx, {
        type: "pie",
        data: {
            labels: ["Approved", "Rejected"],
            datasets: [{
                data: [approvedCount, rejectedCount],
                backgroundColor: ["green", "red"]
            }]
        }
    });
}

function drawIncomeLoanChart(income, loan) {
    const ctx = document.getElementById("incomeLoanChart").getContext("2d");

    if (incomeLoanChart) incomeLoanChart.destroy();

    incomeLoanChart = new Chart(ctx, {
        type: "bar",
        data: {
            labels: ["Income", "Loan Amount"],
            datasets: [{
                label: "Amount",
                data: [income, loan],
                backgroundColor: ["blue", "orange"]
            }]
        }
    });
}
