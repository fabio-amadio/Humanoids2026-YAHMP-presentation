let currentSlideIndex = 0;
let slides = [];
let mediaPausedForPrint = false;

// Load and play videos only while their slide and reveal are visible.
function syncSlideVideos() {
  document.querySelectorAll('#presentation video[data-slide-video]').forEach(video => {
    const visible = video.closest('.slide').classList.contains('is-active') &&
      video.getClientRects().length > 0 && getComputedStyle(video).visibility === 'visible' &&
      !document.hidden &&
      !mediaPausedForPrint && !document.body.classList.contains('printing-steps');
    if (!visible) {
      video.pause();
      video.dataset.active = 'false';
      return;
    }
    if (video.dataset.active === 'true') return;
    if (!video.getAttribute('src')) {
      video.src = video.dataset.src;
      video.load();
    }
    video.muted = true;
    video.currentTime = 0;
    video.dataset.active = 'true';
    video.play().catch(() => {}); // The local poster remains if playback is unavailable.
  });
}

// Initialize presentation on load
document.addEventListener("DOMContentLoaded", () => {
  slides = document.querySelectorAll('#presentation .slide');

  if (slides.length > 0) {
    slides[currentSlideIndex].classList.add('is-active');
    syncSlideVideos();
  }

  document.querySelectorAll('video[data-slide-video]').forEach(video => {
    // Let the native controls handle playback, seeking, and keyboard input.
    // Keep those gestures from also navigating the presentation.
    ['keydown', 'touchstart', 'touchend'].forEach(type => {
      video.addEventListener(type, event => event.stopPropagation());
    });
  });
});

document.addEventListener('visibilitychange', syncSlideVideos);

// Elements with the same reveal group appear together, in document order.
function getRevealSteps(slide) {
  const steps = new Map();
  slide.querySelectorAll('.hidden').forEach(element => {
    const key = element.dataset.revealGroup || element;
    if (!steps.has(key)) steps.set(key, []);
    steps.get(key).push(element);
  });
  return Array.from(steps.values());
}

function showStep(step, visible) {
  step.forEach(element => element.classList.toggle('is-visible', visible));
}

function navigateNext() {
  if (slides.length === 0) return;

  const currentSlide = slides[currentSlideIndex];
  const steps = getRevealSteps(currentSlide);
  const next = steps.find(([element]) => !element.classList.contains('is-visible'));

  if (next) {
    showStep(next, true);
  } else {
    // Go to next slide if we aren't on the last one
    if (currentSlideIndex < slides.length - 1) {
      // Hide current slide and reset its animations so they play if we go back
      currentSlide.classList.remove('is-active');
      steps.forEach(step => showStep(step, false));

      // Move to next slide
      currentSlideIndex++;
      slides[currentSlideIndex].classList.add('is-active');
    }
  }
  syncSlideVideos();
}

function navigatePrev() {
  if (slides.length === 0) return;

  const currentSlide = slides[currentSlideIndex];
  const steps = getRevealSteps(currentSlide);
  const visibleSteps = steps.filter(([element]) => element.classList.contains('is-visible'));

  if (visibleSteps.length > 0) {
    // Undo the last revealed step
    showStep(visibleSteps[visibleSteps.length - 1], false);
  } else {
    // Go to previous slide if we aren't on the first one
    if (currentSlideIndex > 0) {
      currentSlide.classList.remove('is-active');

      currentSlideIndex--;
      slides[currentSlideIndex].classList.add('is-active');

      // Show all steps when returning to the previous slide.
      getRevealSteps(slides[currentSlideIndex]).forEach(step => showStep(step, true));
    }
  }
  syncSlideVideos();
}

// 1. Keyboard Navigation
document.addEventListener('keydown', function(event) {
  if (event.key === 'ArrowDown' || event.key === 'ArrowRight') {
    navigateNext();
  } else if (event.key === 'ArrowUp' || event.key === 'ArrowLeft') {
    navigatePrev();
  }
});

// 2. Swipe Navigation
let touchStartX = 0;
let touchStartY = 0;
let touchEndX = 0;
let touchEndY = 0;
const SWIPE_THRESHOLD = 50; // Minimum pixel distance to register as a swipe

document.addEventListener('touchstart', function(event) {
  touchStartX = event.changedTouches[0].screenX;
  touchStartY = event.changedTouches[0].screenY;
}, { passive: true });

document.addEventListener('touchend', function(event) {
  touchEndX = event.changedTouches[0].screenX;
  touchEndY = event.changedTouches[0].screenY;
  handleSwipe();
}, { passive: true });

function handleSwipe() {
  const deltaX = touchEndX - touchStartX;
  const deltaY = touchEndY - touchStartY;

  // Check if the swipe is mostly horizontal to ignore vertical scrolling
  if (Math.abs(deltaX) > Math.abs(deltaY) && Math.abs(deltaX) > SWIPE_THRESHOLD) {
    if (deltaX < 0) {
      // Swiped Left (Pulling from the right -> Next)
      navigateNext();
    } else {
      // Swiped Right (Pulling from the left -> Previous)
      navigatePrev();
    }
  }
}

// Print copies preserve the live slide and its current reveal state.
let printWithSteps = new URLSearchParams(window.location.search).get('print') === 'steps';
let printSlides = null;

function prepareStepPrint() {
  if (!printWithSteps || printSlides) return;
  printSlides = document.createElement('div');
  printSlides.id = 'step-print-slides';
  printSlides.setAttribute('aria-hidden', 'true');

  slides.forEach(slide => {
    const stepCount = getRevealSteps(slide).length;
    // Include the initial state, then one cumulative state per reveal.
    for (let revealed = 0; revealed <= stepCount; revealed++) {
      const copy = slide.cloneNode(true);
      copy.removeAttribute('id');
      copy.querySelectorAll('[id]').forEach(element => element.removeAttribute('id'));
      getRevealSteps(copy).forEach((step, index) => {
        showStep(step, index < revealed);
        step.forEach(element => element.classList.toggle('print-step-pending', index >= revealed));
      });
      printSlides.appendChild(copy);
    }
  });

  document.body.appendChild(printSlides);
  document.body.classList.add('printing-steps');
}

function finishStepPrint() {
  if (printSlides) printSlides.remove();
  printSlides = null;
  document.body.classList.remove('printing-steps');
  printWithSteps = new URLSearchParams(window.location.search).get('print') === 'steps';
}

window.addEventListener('beforeprint', () => {
  mediaPausedForPrint = true;
  syncSlideVideos();
  prepareStepPrint();
});
window.addEventListener('afterprint', () => {
  finishStepPrint();
  mediaPausedForPrint = false;
  syncSlideVideos();
});

// Keep export controls off the slides; invoke the print dialog by shortcut.
document.addEventListener('keydown', event => {
  if (event.altKey && event.shiftKey && event.code === 'KeyE') {
    if (!slides.length || event.repeat) return;
    event.preventDefault();
    mediaPausedForPrint = true;
    syncSlideVideos();
    printWithSteps = true;
    prepareStepPrint();
    window.print();
  }
});
