const ENQUIRY_WA_NUMBER = '919711110458';

// Search Modal Toggle
function openSearchModal() {
  document.getElementById('searchModal')?.classList.remove('hidden');
}
function closeSearchModal() {
  document.getElementById('searchModal')?.classList.add('hidden');
}

// Off-canvas Info / Mobile Drawer Toggle
function openDrawer() {
  document.getElementById('infoDrawer')?.classList.remove('translate-x-full');
  document.getElementById('drawerBackdrop')?.classList.remove('hidden');
}
function closeDrawer() {
  document.getElementById('infoDrawer')?.classList.add('translate-x-full');
  document.getElementById('drawerBackdrop')?.classList.add('hidden');
}

// ========== HERO SLIDER FUNCTIONALITY ==========
let heroCurrentSlide = 0;
let heroSliderContainer = null;
let heroSlides = [];
let heroDots = [];
let heroAutoplayInterval = null;

function heroSliderInit() {
  heroSliderContainer = document.querySelector('.hero-slider');
  heroSlides = document.querySelectorAll('.hero-slide');
  heroDots = document.querySelectorAll('.hero-dot');
  
  if (!heroSliderContainer || heroSlides.length === 0) return;
  
  // Start autoplay
  heroStartAutoplay();
  
  // Pause autoplay on hover
  const sliderSection = document.querySelector('.hero-slider-section');
  if (sliderSection) {
    sliderSection.addEventListener('mouseenter', heroStopAutoplay);
    sliderSection.addEventListener('mouseleave', heroStartAutoplay);
  }
}

function heroSliderGoTo(index) {
  if (index < 0) index = heroSlides.length - 1;
  if (index >= heroSlides.length) index = 0;
  
  // Update transform to slide horizontally
  const translateX = -(index * 100);
  heroSliderContainer.style.transform = `translateX(${translateX}%)`;
  
  // Update dots
  heroDots.forEach(dot => dot.classList.remove('active'));
  heroDots[index].classList.add('active');
  
  heroCurrentSlide = index;
}

function heroSliderNext() {
  heroSliderGoTo(heroCurrentSlide + 1);
}

function heroSliderPrev() {
  heroSliderGoTo(heroCurrentSlide - 1);
}

function heroStartAutoplay() {
  heroStopAutoplay(); // Clear any existing interval
  heroAutoplayInterval = setInterval(() => {
    heroSliderNext();
  }, 3000); // Change slide every 3 seconds
}

function heroStopAutoplay() {
  if (heroAutoplayInterval) {
    clearInterval(heroAutoplayInterval);
    heroAutoplayInterval = null;
  }
}

// Initialize slider when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
  heroSliderInit();
});

// Generic Lead Form Handler -> Direct WhatsApp (no readonly DB fetch)
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('form[data-lead-form]').forEach((form) => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const statusBox = form.querySelector('[data-form-status]');
      const formData = new FormData(form);
      const name = (formData.get('name') || '').toString().trim();
      const rawPhone = (formData.get('phone') || '').toString().replace(/\D/g, '').replace(/^(91|0)/, '');
      const email = (formData.get('email') || '').toString().trim();
      const city = (formData.get('city') || '').toString().trim();
      const source = (formData.get('source') || 'Website Enquiry').toString().trim();
      const msg = (formData.get('message') || '').toString().trim();

      if (!name || !/^[6-9]\d{9}$/.test(rawPhone)) {
        if (statusBox) {
          statusBox.className = 'text-red-600 bg-red-50 p-3 rounded-lg text-sm font-medium';
          statusBox.textContent = 'Please enter your name and a valid 10-digit Indian mobile number.';
          statusBox.classList.remove('hidden');
        }
        return;
      }

      const waText = `New solar enquiry (${source})\nName: ${name}\nMobile: ${rawPhone}\nEmail: ${email || 'N/A'}\nCity: ${city || 'N/A'}${msg ? '\nMessage: ' + msg : ''}`;
      window.open(`https://wa.me/${ENQUIRY_WA_NUMBER}?text=${encodeURIComponent(waText)}`, '_blank');

      if (statusBox) {
        statusBox.className = 'text-emerald-700 bg-emerald-50 p-3 rounded-lg text-sm font-medium';
        statusBox.textContent = 'WhatsApp is opening. Press Send to complete your enquiry.';
        statusBox.classList.remove('hidden');
      }
      form.reset();
    });
  });

  // Fast Count-Up Animation for Stats Counter
  const counters = document.querySelectorAll('[data-counter-target]');
  if (counters.length > 0) {
    const animateCounter = (el) => {
      const raw = el.getAttribute('data-counter-target') || '';
      const match = raw.match(/^(\d+)(.*)$/);
      if (!match) return;
      const target = parseInt(match[1], 10);
      const suffix = match[2] || '';
      const duration = 1600; // normal smooth 1.6s count-up
      const startTime = performance.now();

      const step = (now) => {
        const progress = Math.min((now - startTime) / duration, 1);
        const eased = 1 - Math.pow(1 - progress, 3); // easeOutCubic
        const current = Math.floor(eased * target);
        el.textContent = current + suffix;
        if (progress < 1) {
          el._animFrame = requestAnimationFrame(step);
        } else {
          el.textContent = target + suffix;
        }
      };
      if (el._animFrame) cancelAnimationFrame(el._animFrame);
      el._animFrame = requestAnimationFrame(step);
    };

    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          animateCounter(entry.target);
        } else {
          if (entry.target._animFrame) cancelAnimationFrame(entry.target._animFrame);
          const raw = entry.target.getAttribute('data-counter-target') || '';
          const match = raw.match(/^(\d+)(.*)$/);
          if (match) entry.target.textContent = '0' + (match[2] || '');
        }
      });
    }, { threshold: 0.15 });

    counters.forEach((c) => {
      const raw = c.getAttribute('data-counter-target') || '';
      const match = raw.match(/^(\d+)(.*)$/);
      if (match) c.textContent = '0' + (match[2] || '');
      observer.observe(c);
    });
  }

  // Letter-by-letter pop effect on hover (never split words mid-word)
  document.querySelectorAll('[data-pop-letters]').forEach((el) => {
    const text = el.textContent.trim();
    el.innerHTML = text
      .split(/\s+/)
      .map(
        (word) =>
          `<span class="inline-block whitespace-nowrap">${word
            .split('')
            .map((ch) => `<span class="pop-letter">${ch}</span>`)
            .join('')}</span>`
      )
      .join(' ');
  });

  // Staggered Scroll Reveal for Feature Cards
  const revealCards = document.querySelectorAll('.reveal-card');
  if (revealCards.length > 0) {
    const revealObs = new IntersectionObserver((entries, obs) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          obs.unobserve(entry.target);
        }
      });
    }, { threshold: 0.15 });
    revealCards.forEach((card) => revealObs.observe(card));
  }

  // Header Scroll Behaviour: hide top bar, keep dark blue header fixed with soft shadow
  const topBar = document.getElementById('topBar');
  const mainHeader = document.getElementById('mainHeader');
  if (topBar && mainHeader) {
    const onScroll = () => {
      if (window.scrollY > 24) {
        topBar.classList.add('!h-0', 'opacity-0', 'border-b-0');
        mainHeader.classList.add('shadow-lg');
      } else {
        topBar.classList.remove('!h-0', 'opacity-0', 'border-b-0');
        mainHeader.classList.remove('shadow-lg');
      }
    };
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  // Desktop-only WhatsApp bubble: show once after 8 seconds, hide near forms
  const waBubble = document.getElementById('waBubble');
  if (waBubble && window.innerWidth >= 1024) {
    setTimeout(() => {
      waBubble.classList.remove('hidden');
      waBubble.classList.add('lg:flex');
    }, 8000);
  }

  // Custom Gold Cursor (desktop/fine-pointer only, respects reduced motion)
  const canHover = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (canHover && !reducedMotion) {
    const dot = document.createElement('div');
    dot.id = 'psCursorDot';
    const ring = document.createElement('div');
    ring.id = 'psCursorRing';
    document.body.appendChild(dot);
    document.body.appendChild(ring);
    document.body.classList.add('ps-custom-cursor');

    let mx = -100, my = -100, rx = -100, ry = -100, scale = 1;
    let visible = false;

    document.addEventListener('mousemove', (e) => {
      mx = e.clientX;
      my = e.clientY;
      if (!visible) {
        visible = true;
        dot.style.opacity = '1';
        ring.style.opacity = '1';
      }
      const overInput = e.target.closest('input, textarea, select');
      dot.style.opacity = overInput ? '0' : '1';
      ring.style.opacity = overInput ? '0' : '1';
      ring.classList.toggle('is-hover', Boolean(e.target.closest('a, button')));

      const onDark = Boolean(e.target.closest('#topBar, #mainHeader, #heroSection, footer, .bg-brand-navy, .bg-brand-blue, .bg-brand-dark'));
      dot.classList.toggle('is-light', onDark);
      ring.classList.toggle('is-light', onDark);
    });

    document.addEventListener('mouseleave', () => {
      visible = false;
      dot.style.opacity = '0';
      ring.style.opacity = '0';
    });

    document.addEventListener('mousedown', () => { scale = 0.82; });
    document.addEventListener('mouseup', () => { scale = 1; });

    const renderCursor = () => {
      rx += (mx - rx) * 0.18;
      ry += (my - ry) * 0.18;
      dot.style.transform = `translate3d(${mx}px, ${my}px, 0)`;
      ring.style.transform = `translate3d(${rx}px, ${ry}px, 0) scale(${scale})`;
      requestAnimationFrame(renderCursor);
    };
    requestAnimationFrame(renderCursor);
  }
});
