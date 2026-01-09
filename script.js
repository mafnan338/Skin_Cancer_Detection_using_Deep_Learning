function showPreview(event) {
  const file = event.target.files[0];
  const preview = document.getElementById("previewImg");
  const icon = document.getElementById("uploadIcon");
  const text = document.getElementById("uploadText");

  preview.src = URL.createObjectURL(file);
  preview.style.display = "block";

  // Hide icon + text when image is uploaded
  icon.style.display = "none";
  text.style.display = "none";
}

async function predict() {
  const fileInput = document.getElementById("imageInput");
  const resultBox = document.getElementById("result");

  if (!fileInput.files[0]) {
    alert("Please upload an image!");
    return;
  }

  let formData = new FormData();
  formData.append("file", fileInput.files[0]);

  resultBox.innerHTML = "Processing...";

  try {
    let res = await fetch("http://127.0.0.1:8000/predict", {
      method: "POST",
      body: formData,
    });

    let data = await res.json();

    resultBox.innerHTML = `
          Type : <span style="color:#4a4aff">${data.class}</span><br>
          Prediction : <span style="color:red">${data.diagnosis}</span><br>
          Confidence : <b>${data.confidence}</b>
      `;
  } catch (err) {
    resultBox.innerHTML = "Error connecting to the API!";
    console.log(err);
  }
}
