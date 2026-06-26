document.addEventListener('DOMContentLoaded', function () {
    var revealElements = document.querySelectorAll('.reveal, .reveal-card');

    var observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
            }
        });
    }, {
        threshold: 0.15,
    });

    revealElements.forEach(function (element) {
        observer.observe(element);
    });
});
