const form = document.getElementById("story-form");
const generateBtn = document.getElementById("generate-btn");
const emptyState = document.getElementById("empty-state");
const loadingState = document.getElementById("loading-state");
const storyOutput = document.getElementById("story-output");
const storyText = document.getElementById("story-text");
const errorState = document.getElementById("error-state");
const copyBtn = document.getElementById("copy-btn");
const againBtn = document.getElementById("again-btn");

function showState(state) {
  [emptyState, loadingState, storyOutput, errorState].forEach(el => el.classList.add("hidden"));
  state.classList.remove("hidden");
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const payload = {
    genre: document.getElementById("genre").value,
    theme: document.getElementById("theme").value,
    character: document.getElementById("character").value,
    length: document.querySelector('input[name="length"]:checked').value
  };
  generateBtn.disabled = true;
  generateBtn.innerHTML = "Creating your story…";
  showState(loadingState);

  try {
    const response = await fetch("/generate", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(payload)
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "Something went wrong.");
    storyText.textContent = result.story;
    showState(storyOutput);
  } catch (error) {
    errorState.textContent = error.message || "Unable to generate a story. Please try again.";
    showState(errorState);
  } finally {
    generateBtn.disabled = false;
    generateBtn.innerHTML = '<span>✦</span> Generate my story <span class="arrow">→</span>';
  }
});

copyBtn.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(storyText.innerText);
    copyBtn.textContent = "Copied ✓";
    setTimeout(() => copyBtn.textContent = "Copy story ↗", 1600);
  } catch {
    copyBtn.textContent = "Select and copy";
  }
});

againBtn.addEventListener("click", () => form.requestSubmit());
