const fileInput = document.querySelector('input[type="file"]');
const canvas = document.getElementById("imageCanvas");
const ctx = canvas.getContext("2d");

let img = new Image();
let isDragging = false;
let startX, startY, endX, endY;

fileInput.addEventListener("change", () => {
    const file = fileInput.files[0];
    if (file) {
        const reader = new FileReader();
        reader.onload = e => {
            img.onload = () => {
                canvas.width = img.width;
                canvas.height = img.height;
                ctx.drawImage(img, 0, 0);
            };
            img.src = e.target.result;
        };
        reader.readAsDataURL(file);
    }
});

canvas.addEventListener("mousedown", e => {
    if (document.querySelector('input[value="manual"]').checked) {
        isDragging = true;
        startX = e.offsetX;
        startY = e.offsetY;
    }
});

canvas.addEventListener("mousemove", e => {
    if (isDragging) {
        endX = e.offsetX;
        endY = e.offsetY;
        ctx.drawImage(img, 0, 0);
        ctx.strokeStyle = "red";
        ctx.lineWidth = 2;
        ctx.strokeRect(startX, startY, endX - startX, endY - startY);
    }
});

canvas.addEventListener("mouseup", () => {
    isDragging = false;
});
