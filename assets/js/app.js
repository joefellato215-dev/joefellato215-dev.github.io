(() => {
  "use strict";

  const header = document.getElementById("site-header");
  const heroImage = document.querySelector(".hero-image");
  const revealItems = document.querySelectorAll(".reveal");

  const reduceMotion = window.matchMedia(
    "(prefers-reduced-motion: reduce)"
  ).matches;

  const updateHeader = () => {
    if (!header) return;
    header.classList.toggle("scrolled", window.scrollY > 40);
  };

  const updateParallax = () => {
    if (!heroImage || reduceMotion) return;

    const y = Math.min(window.scrollY * 0.16, 90);
    const scale = 1.1 + Math.min(window.scrollY * 0.00008, 0.035);

    heroImage.style.transform =
      `translate3d(0, ${y}px, 0) scale(${scale})`;
  };

  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver(
      (entries, obs) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          entry.target.classList.add("active");
          obs.unobserve(entry.target);
        });
      },
      {
        threshold: 0.12,
        rootMargin: "0px 0px -40px"
      }
    );

    revealItems.forEach((item) => observer.observe(item));
  } else {
    revealItems.forEach((item) => item.classList.add("active"));
  }

  updateHeader();
  updateParallax();

  let ticking = false;

  window.addEventListener(
    "scroll",
    () => {
      if (ticking) return;

      window.requestAnimationFrame(() => {
        updateHeader();
        updateParallax();
        ticking = false;
      });

      ticking = true;
    },
    { passive: true }
  );
})();
