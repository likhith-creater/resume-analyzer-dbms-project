document.addEventListener('DOMContentLoaded', function () {
  const dropZone = document.getElementById('dropZone');
  const fileInput = document.getElementById('resume');
  if (!dropZone || !fileInput) return;
  dropZone.addEventListener('dragover', function (e) {
    e.preventDefault();
    dropZone.style.background = '#d0d8ff';
  });
  dropZone.addEventListener('dragleave', function () {
    dropZone.style.background = '';
  });
  dropZone.addEventListener('drop', function (e) {
    e.preventDefault();
    dropZone.style.background = '';
    const files = e.dataTransfer.files;
    if (files.length > 0) {
      fileInput.files = files;
      document.getElementById('fileName').textContent = '✅ ' + files[0].name;
    }
  });
});