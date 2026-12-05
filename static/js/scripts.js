const video = document.getElementById("video");
const canvas = document.getElementById("canvas");
const resultBox = document.getElementById("result");

navigator.mediaDevices.getUserMedia({ video: true})
.then(stream => {
    video.srcObject = stream;
})

console.log("Button clicked");
async function capture(){
  try{
    const context = canvas.getContext("2d");

    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;

    context.drawImage(video,0,0);

    const blob = await new Promise(resolve =>
        canvas.toBlob(resolve,"image/jpeg")
    );

    const formData = new FormData();
    formData.append("file", blob);

    resultBox.innerText = "Analyzing face....";

    const response = await fetch("/analyze",{
        method:"POST",
        body:formData
    });

    const data = await response.json();

    resultBox.innerHTML = 
    `
    Emotion: ${data.emotion} <br>
    Age: ${data.age} <br>
    Gender: ${data.gender} <br>
    Race: ${data.race}
    `;
   } catch(error){
     console.error(error);
        resultBox.innerText = "Error analyzing face.";
   }
}