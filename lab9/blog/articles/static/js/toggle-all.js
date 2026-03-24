$(document).ready(function() {
    var $posts = $('.one-post');
    var $foldButtons = $('.fold-button');
    var $toggleBtn = $('#toggle-all-posts');

    function updateToggleButtonText() {
        var allFolded = $posts.length === $posts.filter('.folded').length;
        $toggleBtn.text(allFolded ? 'Развернуть все' : 'Свернуть все');
    }

    function toggleAllPosts() {
        var shouldFold = $posts.length !== $posts.filter('.folded').length;
        $posts.each(function() {
            var $post = $(this);
            var $button = $post.find('.fold-button');
            if (shouldFold && !$post.hasClass('folded')) {
                $post.addClass('folded');
                $button.text('развернуть');
            } else if (!shouldFold && $post.hasClass('folded')) {
                $post.removeClass('folded');
                $button.text('свернуть');
            }
        });
        updateToggleButtonText();
    }

    $toggleBtn.on('click', function(e) {
        e.preventDefault();
        toggleAllPosts();
    });

    $foldButtons.on('click', function() {
        setTimeout(updateToggleButtonText, 50);
    });

    updateToggleButtonText();
});