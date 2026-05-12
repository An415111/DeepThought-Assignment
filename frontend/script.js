async function analyzeTranscript() {

  const transcript = document.getElementById("transcript").value;

  const resultDiv = document.getElementById("result");

  resultDiv.innerHTML = "Analyzing...";

  try {

    const response = await fetch("http://127.0.0.1:5000/analyze", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        transcript: transcript
      })
    });

    const data = await response.json();

    // Handle backend errors
    if (data.error) {
      resultDiv.innerHTML = `
        <h2>Error</h2>
        <p>${data.error}</p>
      `;
      return;
    }

    resultDiv.innerHTML = `
      <h2>Analysis Result</h2>

      <p><strong>Score:</strong> ${data.score}/10</p>

      <p><strong>Confidence:</strong> ${(data.confidence * 100).toFixed(0)}%</p>

      <p><strong>Strengths:</strong></p>
      <ul>
        ${data.strengths.map(item => `<li>${item}</li>`).join("")}
      </ul>

      <p><strong>Weaknesses:</strong></p>
      <ul>
        ${data.weaknesses.map(item => `<li>${item}</li>`).join("")}
      </ul>

      <p><strong>Validated Evidence:</strong></p>
      <ul>
        ${data.validated_evidence.map(item => `<li>${item}</li>`).join("")}
      </ul>
    `;

  } catch (error) {

    resultDiv.innerHTML = `
      <h2>Error</h2>
      <p>Failed to analyze transcript</p>
    `;

    console.log(error);
  }
}