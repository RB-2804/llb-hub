// script.js
function checkPasswordMatch() {
    var password = document.getElementById("mdp").value;
    var confirmPassword = document.getElementById("mdp_verif").value;
    var matchIcon = document.getElementById("password-match-icon");
    var mismatchIcon = document.getElementById("password-mismatch-icon");
    var matchIconVerif = document.getElementById("password-match-icon-verif");
    var mismatchIconVerif = document.getElementById("password-mismatch-icon-verif");

    if (password === confirmPassword && password !== '' && confirmPassword !== '') {
        matchIcon.style.display = "inline";
        mismatchIcon.style.display = "none";
        matchIconVerif.style.display = "inline";
        mismatchIconVerif.style.display = "none";
    } else if ((password !== '' || confirmPassword !== '') && password !== confirmPassword) {
        matchIcon.style.display = "none";
        mismatchIcon.style.display = "inline";
        matchIconVerif.style.display = "none";
        mismatchIconVerif.style.display = "inline";
    } else {
        matchIcon.style.display = "none";
        mismatchIcon.style.display = "none";
        matchIconVerif.style.display = "none";
        mismatchIconVerif.style.display = "none";
    }
}
