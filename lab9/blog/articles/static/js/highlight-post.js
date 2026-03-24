$(document).ready(function(){
    // Эффект подсветки поста при наведении
    $('.one-post').hover(function(event){
        $(event.currentTarget).find('.one-post-shadow').animate({opacity: '0.1'}, 300);
    }, function(event){
        $(event.currentTarget).find('.one-post-shadow').animate({opacity: '0'}, 300);
    });

    // Эффект увеличения логотипа при наведении
    $('.header img').hover(function(){
        $(this).animate({width: '+=20px'}, 200);
    }, function(){
        $(this).animate({width: '-=20px'}, 200);
    });
});