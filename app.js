// --- STATE MANAGEMENT ---
let currentInput = "0";
let previousInput = "";
let currentOperator = null;
let operatorSymbol = "";

const display = document.getElementById("calc-display");
const history = document.getElementById("calc-history");
const convDisplay = document.getElementById("conv-display");
const convError = document.getElementById("conv-error");

// --- TAB SWITCHER ---
function switchTab(tab) {
    document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.toggle('active'));
    document.querySelectorAll('.tab-content').forEach(content => content.classList.remove('active'));
    document.getElementById(`${tab}-tab`).classList.add('active');
}

// --- ARITHMETIC UI LOGIC ---
function updateDisplay() {
    display.innerText = currentInput;
    history.innerText = previousInput ? `${previousInput} ${operatorSymbol}` : "";
}

function appendNumber(num) {
    if (currentInput === "0" && num !== '.') {
        currentInput = num.toString();
    } else {
        if (num === '.' && currentInput.includes('.')) return;
        currentInput += num.toString();
    }
    updateDisplay();
}

function clearCalculator() {
    currentInput = "0";
    previousInput = "";
    currentOperator = null;
    operatorSymbol = "";
    updateDisplay();
}

function setOperator(op) {
    const symbols = { add: "+", sub: "−", mul: "×", div: "÷" };
    if (currentInput === "0" && !previousInput) return;
    
    if (previousInput && currentInput !== "0") {
        calculateResult();
    }
    
    currentOperator = op;
    operatorSymbol = symbols[op];
    previousInput = currentInput;
    currentInput = "0";
    updateDisplay();
}

// --- BACKEND API CALLS ---
// Wait for Pyodide to be ready
async function waitForPyodide() {
    while (!window.pyodide) {
        await new Promise(resolve => setTimeout(resolve, 100));
    }
}

async function calculateResult() {
    if (!currentOperator || !previousInput) return;

    await waitForPyodide();

    try {
        const result = await window.pyodide.runPython(`engine.arithmetic('${currentOperator}', ${parseFloat(previousInput)}, ${parseFloat(currentInput)})`);
        currentInput = result.toString();
        previousInput = "";
        currentOperator = null;
        updateDisplay();
    } catch (err) {
        alert(err.message);
        clearCalculator();
    }
}

async function convertNumber() {
    const mode = document.getElementById('conv-mode').value;
    const value = document.getElementById('conv-input').value.trim();
    convError.innerText = "";

    if (!value) {
        convError.innerText = "Please enter a value.";
        return;
    }

    await waitForPyodide();

    try {
        const result = await window.pyodide.runPython(`engine.convert('${mode}', '${value}')`);
        convDisplay.innerText = result;
    } catch (err) {
        convDisplay.innerText = "0";
        convError.innerText = err.message;
    }
}