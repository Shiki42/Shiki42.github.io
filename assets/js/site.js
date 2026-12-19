const root = document.documentElement;
const header = document.querySelector('.site-header');
const navigation = document.querySelector('#navigation');
const menuToggle = document.querySelector('.menu-toggle');
const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
const mobileNavigation = window.matchMedia('(max-width: 760px)');

function closeMenu() {
  header.classList.remove('menu-open');
  menuToggle.setAttribute('aria-expanded', 'false');
  menuToggle.textContent = 'Menu';
}

menuToggle.addEventListener('click', () => {
  const open = header.classList.toggle('menu-open');
  menuToggle.setAttribute('aria-expanded', String(open));
  menuToggle.textContent = open ? 'Close' : 'Menu';
});

navigation.addEventListener('click', (event) => {
  if (event.target.closest('a')) closeMenu();
});

document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && header.classList.contains('menu-open')) {
    closeMenu();
    menuToggle.focus();
  }
});

document.addEventListener('pointerdown', (event) => {
  if (!header.contains(event.target)) closeMenu();
});

mobileNavigation.addEventListener('change', closeMenu);

const revealObserver = new IntersectionObserver((entries) => {
  for (const entry of entries) {
    if (entry.isIntersecting) {
      entry.target.classList.remove('is-pending');
      revealObserver.unobserve(entry.target);
    }
  }
}, { threshold: 0.06, rootMargin: '0px 0px -24px 0px' });

for (const element of document.querySelectorAll('.reveal')) {
  if (!reducedMotion.matches && element.getBoundingClientRect().top > window.innerHeight) {
    element.classList.add('is-pending');
    revealObserver.observe(element);
  }
}

// A keyboard jump must never land on content waiting for a visual reveal.
document.addEventListener('focusin', (event) => {
  const section = event.target.closest('.reveal');
  if (section) {
    section.classList.remove('is-pending');
    revealObserver.unobserve(section);
  }
});

function showAllPending() {
  revealObserver.disconnect();
  document.querySelectorAll('.is-pending').forEach((element) => element.classList.remove('is-pending'));
}

reducedMotion.addEventListener('change', () => {
  if (reducedMotion.matches) showAllPending();
});

menuToggle.hidden = false;
root.classList.add('js');
