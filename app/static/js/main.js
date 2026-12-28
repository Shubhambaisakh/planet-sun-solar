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

// Generic AJAX Lead Form Handler
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('form[data-lead-form]').forEach((form) => {
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const btn = form.querySelector('button[type="submit"]');
      const statusBox = form.querySelector('[data-form-status]');
      const originalText = btn ? btn.innerHTML : '';

      if (btn) {
        btn.disabled = true;
        btn.innerHTML = 'Submitting...';
      }

      try {
        const formData = new FormData(form);
        const res = await fetch('/api/leads', {
          method: 'POST',
          body: formData,
        });
        const data = await res.json();
        if (statusBox) {
          statusBox.classList.remove('hidden', 'text-red-600', 'bg-red-50');
          statusBox.classList.add('text-emerald-700', 'bg-emerald-50', 'p-3', 'rounded-lg', 'text-sm', 'font-medium');
          statusBox.textContent = data.message || 'Submitted successfully! Redirecting to WhatsApp...';
        }
        const name = formData.get('name') || '';
        const phone = formData.get('phone') || '';
        const email = formData.get('email') || '';
        const city = formData.get('city') || '';
        const source = formData.get('source') || 'Website Enquiry';
        const msg = formData.get('message') || '';
        const waText = `Hello Planet Sun India,\nNew ${source}:\nName: ${name}\nPhone: ${phone}\nEmail: ${email}\nCity: ${city}${msg ? '\nMessage: ' + msg : ''}`;
        window.open(`https://wa.me/919711110458?text=${encodeURIComponent(waText)}`, '_blank');
        form.reset();
      } catch (err) {
        if (statusBox) {
          statusBox.classList.remove('hidden', 'text-emerald-700', 'bg-emerald-50');
          statusBox.classList.add('text-red-600', 'bg-red-50', 'p-3', 'rounded-lg', 'text-sm', 'font-medium');
          statusBox.textContent = 'Something went wrong. Please try again.';
        }
      } finally {
        if (btn) {
          btn.disabled = false;
          btn.innerHTML = originalText;
        }
      }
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

  // Header Scroll Behaviour: hide top bar, turn see-through header solid navy on scroll
  const topBar = document.getElementById('topBar');
  const mainHeader = document.getElementById('mainHeader');
  if (topBar && mainHeader) {
    const onScroll = () => {
      if (window.scrollY > 24) {
        topBar.classList.add('!h-0', 'opacity-0', 'border-b-0');
        mainHeader.classList.remove('bg-[#061B4E]/45', 'backdrop-blur-md');
        mainHeader.classList.add('bg-[#061B4E]', 'shadow-lg');
      } else {
        topBar.classList.remove('!h-0', 'opacity-0', 'border-b-0');
        mainHeader.classList.add('bg-[#061B4E]/45', 'backdrop-blur-md');
        mainHeader.classList.remove('bg-[#061B4E]', 'shadow-lg');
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
});
