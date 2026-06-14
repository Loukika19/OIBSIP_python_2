alert("JavaScript Loaded!");
let historyData = [];

function calculateBMI() {

    const weight = parseFloat(document.getElementById("weight").value);
    const height = parseFloat(document.getElementById("height").value);

    if (!weight || !height || weight <= 0 || height <= 0) {
        document.getElementById("result").innerHTML =
            "Please enter valid weight and height.";
        return;
    }

    const bmi = weight / (height * height);

    let category = "";

    if (bmi < 18.5) {
        category = "Underweight";
    }
    else if (bmi < 25) {
        category = "Normal Weight";
    }
    else if (bmi < 30) {
        category = "Overweight";
    }
    else {
        category = "Obese";
    }

    document.getElementById("result").innerHTML =
        `BMI: ${bmi.toFixed(2)} (${category})`;

    historyData.push({
        date: new Date().toLocaleString(),
        weight: weight,
        height: height,
        bmi: bmi.toFixed(2),
        category: category
    });
}

function showHistory() {

    const table = document.getElementById("historyTable");

    table.innerHTML = "";

    historyData.forEach(item => {

        table.innerHTML += `
        <tr>
            <td>${item.date}</td>
            <td>${item.weight}</td>
            <td>${item.height}</td>
            <td>${item.bmi}</td>
            <td>${item.category}</td>
        </tr>
        `;
    });
}