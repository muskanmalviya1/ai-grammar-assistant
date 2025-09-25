async function improveText() {
  const userInput = document.getElementById("userInput").value;
  const resultDiv = document.getElementById("result");

  if (!userInput.trim()) {
    resultDiv.innerHTML = "Please enter some text first!";
    return;
  }

  resultDiv.innerHTML = "Improving...";

  try {
   const response = await fetch("http://127.0.0.1:8000/improve", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ text: userInput })
});

    const data = await response.json();
    if (data.improved_text) {
      resultDiv.innerHTML = data.improved_text;
    } else {
      resultDiv.innerHTML = "Error: " + (data.error || "Unknown error");
    }
  } catch (error) {
    resultDiv.innerHTML = "Could not connect to server!";
    console.error(error);
  }
}

