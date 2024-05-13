document.getElementById('image').addEventListener('change', function() {
    var file = this.files[0];
    var reader = new FileReader();
    reader.onload = function(event) {
        document.getElementById('image-preview').style.display = 'block';
        document.getElementById('image-preview').setAttribute('src', event.target.result);
    }
    reader.readAsDataURL(file);
});
