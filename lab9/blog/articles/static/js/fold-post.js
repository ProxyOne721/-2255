document.addEventListener('DOMContentLoaded', function() {
    var foldButtons = document.getElementsByClassName("fold-button");
    for (var i = 0; i < foldButtons.length; i++) {
        foldButtons[i].addEventListener("click", function(e) {
            var post = e.target.closest('.one-post');
            if (post) {
                post.classList.toggle('folded');
                if (post.classList.contains('folded')) {
                    e.target.innerHTML = "развернуть";
                } else {
                    e.target.innerHTML = "свернуть";
                }
            }
        });
    }
});