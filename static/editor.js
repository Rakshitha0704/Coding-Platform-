const editor = ace.edit("editor");
editor.setTheme("ace/theme/monokai");
editor.session.setMode("ace/mode/python");
editor.setOptions({
  fontSize: "14pt",
  showPrintMargin: false,
  wrap: true
});

async function submitCode(problemId) {
  const code = editor.getValue();

  const response = await fetch("/submit", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ problem_id: problemId, code })
  });

  const data = await response.json();
  document.getElementById("result").innerText = data.result;
}
