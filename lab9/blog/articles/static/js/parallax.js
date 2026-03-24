$(document).ready(function(){
    var yPosition;
    var scrolled = 0;
    var $parallaxElements = $('.icons-for-parallax img');
    var $logo = $('.logo');

    $(window).scroll(function() {
        scrolled = $(window).scrollTop();

        // Движение иконок
        for (var i = 0; i < $parallaxElements.length; i++) {
            yPosition = (scrolled * 0.15 * (i + 1));
            $parallaxElements.eq(i).css({ top: yPosition });
        }

        // Движение логотипа (чуть медленнее)
        var logoY = scrolled * 0.05;
        $logo.css({ transform: 'translateY(' + logoY + 'px)' });
    });
});