// Мобильное меню
document.addEventListener('DOMContentLoaded', function() {
    const mobileMenuBtn = document.querySelector('.mobile-menu-btn');
    const mainNav = document.querySelector('.main-nav ul');
    
    if(mobileMenuBtn) {
        mobileMenuBtn.addEventListener('click', function() {
            mainNav.classList.toggle('active');
        });
    }
    
    // Фильтрация каталога
    const filterButtons = document.querySelectorAll('.filter-btn');
    const itemCards = document.querySelectorAll('.item-card');
    
    if(filterButtons.length > 0) {
        filterButtons.forEach(button => {
            button.addEventListener('click', () => {
                // Удалить активный класс со всех кнопок
                filterButtons.forEach(btn => btn.classList.remove('active'));
                
                // Добавить активный класс к нажатой кнопке
                button.classList.add('active');
                
                const selectedCategory = button.getAttribute('data-category');
                
                // Показать/скрыть карточки в зависимости от категории
                itemCards.forEach(card => {
                    const cardCategory = card.getAttribute('data-category');
                    
                    if(selectedCategory === 'all' || cardCategory === selectedCategory) {
                        card.style.display = 'block';
                    } else {
                        card.style.display = 'none';
                    }
                });
            });
        });
    }
    
    // Плавная прокрутка к якорям
    const links = document.querySelectorAll('a[href^="#"]');
    
    for(const link of links) {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const href = this.getAttribute('href');
            
            if(href !== '#') {
                const targetElement = document.querySelector(href);
                
                if(targetElement) {
                    window.scrollTo({
                        top: targetElement.offsetTop - 70,
                        behavior: 'smooth'
                    });
                }
            }
        });
    }
    
    // Закрытие уведомлений
    setTimeout(() => {
        const flashMessages = document.querySelectorAll('.flash-message');
        flashMessages.forEach(msg => {
            msg.style.opacity = '0';
            setTimeout(() => {
                msg.style.display = 'none';
            }, 500);
        });
    }, 3000);
});