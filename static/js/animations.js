// Animaciones con GSAP
document.addEventListener('DOMContentLoaded', function() {
    console.log('JavaScript cargado correctamente');
    
    // Verificar si GSAP está disponible
    if (typeof gsap === 'undefined') {
        console.error('GSAP no está cargado. Revisa tu conexión a internet.');
        return;
    }
    
    console.log('GSAP cargado correctamente');
    
    // Verificar que los elementos existen
    const formContainer = document.querySelector('.form-container');
    const formGroups = document.querySelectorAll('.form-group');
    const submitBtn = document.querySelector('.submit-btn');
    
    console.log('Elementos encontrados:', {
        container: !!formContainer,
        groups: formGroups.length,
        button: !!submitBtn
    });
    
    // Línea de tiempo de animaciones
    const tl = gsap.timeline();
    
    tl.from('.form-container', {
        duration: 1,
        y: -50,
        opacity: 0,
        scale: 0.9,
        ease: 'back.out(1.2)'
    })
    .from('.form-group', {
        duration: 0.6,
        x: -100,
        opacity: 0,
        stagger: 0.15,
        ease: 'power2.out'
    }, '-=0.5')
    .from('.submit-btn', {
        duration: 0.8,
        scale: 0,
        opacity: 0,
        ease: 'elastic.out(1, 0.5)'
    }, '-=0.2');
    
    // Efecto hover en el botón
    if (submitBtn) {
        submitBtn.addEventListener('mouseenter', () => {
            gsap.to(submitBtn, {
                duration: 0.3,
                scale: 1.05,
                boxShadow: '0 10px 25px rgba(102, 126, 234, 0.4)',
                ease: 'power2.out'
            });
        });
        
        submitBtn.addEventListener('mouseleave', () => {
            gsap.to(submitBtn, {
                duration: 0.3,
                scale: 1,
                boxShadow: 'none',
                ease: 'power2.out'
            });
        });
    }
});