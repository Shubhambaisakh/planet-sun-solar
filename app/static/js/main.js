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
        const res = await fetch('/api/leads', {
          method: 'POST',
          body: new FormData(form),
        });
        const data = await res.json();
        if (statusBox) {
          statusBox.classList.remove('hidden', 'text-red-600', 'bg-red-50');
          statusBox.classList.add('text-emerald-700', 'bg-emerald-50', 'p-3', 'rounded-lg', 'text-sm', 'font-medium');
          statusBox.textContent = data.message || 'Submitted successfully!';
        }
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
});
