/*
 * ==================================================
 * JOEFEL LATO — PORTFOLIO JAVASCRIPT
 * Navigation, reveal animation, contact mailto
 * ==================================================
 */

document.addEventListener("DOMContentLoaded", () => {

  /* ==================================================
     MOBILE NAVIGATION
     ================================================== */

  const menuToggle = document.querySelector(".menu-toggle");
  const siteNav = document.querySelector("#site-nav");

  if (menuToggle && siteNav) {

    menuToggle.addEventListener("click", () => {

      const isOpen = siteNav.classList.toggle("open");

      menuToggle.setAttribute(
        "aria-expanded",
        String(isOpen)
      );

    });

    siteNav.querySelectorAll("a").forEach((link) => {

      link.addEventListener("click", () => {

        siteNav.classList.remove("open");

        menuToggle.setAttribute(
          "aria-expanded",
          "false"
        );

      });

    });

  }


  /* ==================================================
     SMOOTH INTERNAL LINKS
     ================================================== */

  document.querySelectorAll('a[href^="#"]').forEach((link) => {

    link.addEventListener("click", (event) => {

      const targetId = link.getAttribute("href");

      if (!targetId || targetId === "#") {
        return;
      }

      const target = document.querySelector(targetId);

      if (!target) {
        return;
      }

      event.preventDefault();

      target.scrollIntoView({
        behavior: "smooth",
        block: "start"
      });

    });

  });


  /* ==================================================
     SCROLL REVEAL
     ================================================== */
  const revealElements = Array.from(
    document.querySelectorAll(".reveal")
  );

  const revealVisibleElements = () => {
    const viewportHeight =
      window.innerHeight ||
      document.documentElement.clientHeight ||
      0;

    const viewportWidth =
      window.innerWidth ||
      document.documentElement.clientWidth ||
      0;

    revealElements.forEach((element) => {
      if (element.classList.contains("is-visible")) {
        return;
      }

      const rect = element.getBoundingClientRect();

      const verticallyNearViewport =
        rect.bottom > -120 &&
        rect.top < viewportHeight + 120;

      const horizontallyVisible =
        rect.right > 0 &&
        rect.left < viewportWidth;

      if (
        verticallyNearViewport &&
        horizontallyVisible
      ) {
        element.classList.add("is-visible");
      }
    });
  };

  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver(
      (entries, observerInstance) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) {
            return;
          }

          entry.target.classList.add("is-visible");
          observerInstance.unobserve(entry.target);
        });

        revealVisibleElements();
      },
      {
        threshold: 0.01,
        rootMargin: "120px 0px 120px 0px"
      }
    );

    revealElements.forEach((element) => {
      observer.observe(element);
    });
  } else {
    revealVisibleElements();
  }

  let revealFallbackFrame = 0;

  const scheduleRevealFallback = () => {
    if (revealFallbackFrame) {
      return;
    }

    revealFallbackFrame = window.requestAnimationFrame(() => {
      revealFallbackFrame = 0;
      revealVisibleElements();
    });
  };

  window.addEventListener(
    "scroll",
    scheduleRevealFallback,
    { passive: true }
  );

  window.addEventListener(
    "resize",
    scheduleRevealFallback,
    { passive: true }
  );

  window.addEventListener(
    "pageshow",
    scheduleRevealFallback
  );

  scheduleRevealFallback();


  /* ==================================================
     HEADER SCROLL STATE
     ================================================== */

  const header = document.querySelector(".site-header");

  const updateHeader = () => {

    if (!header) {
      return;
    }

    header.classList.toggle(
      "scrolled",
      window.scrollY > 20
    );

  };

  updateHeader();

  window.addEventListener(
    "scroll",
    updateHeader,
    { passive: true }
  );


  /* ==================================================
     CONTACT FORM
     Static-site friendly mailto workflow
     ================================================== */

  const contactForm = document.querySelector("#contact-form");

  if (contactForm) {

    contactForm.addEventListener("submit", (event) => {

      event.preventDefault();

      const formData = new FormData(contactForm);

      const name = String(formData.get("name") || "").trim();
      const email = String(formData.get("email") || "").trim();
      const subject = String(formData.get("subject") || "").trim();
      const message = String(formData.get("message") || "").trim();

      const body = [
        `Name: ${name}`,
        `Email: ${email}`,
        "",
        message
      ].join("\n");

      const mailto =
        "mailto:joefellato215@gmail.com" +
        "?subject=" +
        encodeURIComponent(subject) +
        "&body=" +
        encodeURIComponent(body);

      window.location.href = mailto;

    });

  }


  /* ==================================================
     CURRENT YEAR
     ================================================== */

  const year = document.querySelector("#year");

  if (year) {
    year.textContent = String(new Date().getFullYear());
  }

});


/* ==================================================
   PHASE 9C-R2 — DIRECT 4-LAYER SCROLL PARALLAX
   ================================================== */

(() => {
  const initTrueHeroParallax = () => {
    const hero = document.querySelector(".hero");
    const stage = document.querySelector(".hero-motion-stage");
    const composition = document.querySelector(
      ".hero-motion-composition"
    );
    const background = document.querySelector(
      ".hero-parallax-bg"
    );
    const backgroundImage = background
      ? background.querySelector("img")
      : null;

    if (!hero || !stage || !composition) {
      console.warn(
        "R2: hero parallax elements not found."
      );
      return;
    }

    const panels = {
      primary: composition.querySelector(
        ".hero-motion-panel--primary"
      ),
      secondary: composition.querySelector(
        ".hero-motion-panel--secondary"
      ),
      depth: composition.querySelector(
        ".hero-motion-panel--depth"
      ),
      accent: composition.querySelector(
        ".hero-motion-panel--accent"
      )
    };

    if (
      !panels.primary ||
      !panels.secondary ||
      !panels.depth ||
      !panels.accent
    ) {
      console.warn(
        "R2: four hero panels not found."
      );
      return;
    }

    const reducedMotion = window.matchMedia(
      "(prefers-reduced-motion: reduce)"
    );

    if (reducedMotion.matches) {
      Object.values(panels).forEach((panel) => {
        panel.style.transform = "none";
      });

      if (backgroundImage) {
        backgroundImage.style.transform =
          "translate3d(0, 0, 0) scale(var(--hero-parallax-scale, 1.08))";
      }

      return;
    }

    let ticking = false;

    const clamp = (value, min, max) =>
      Math.min(
        Math.max(value, min),
        max
      );

    const update = () => {
      ticking = false;

      if (reducedMotion.matches) {
        if (backgroundImage) {
          backgroundImage.style.transform =
            "translate3d(0, 0, 0) scale(var(--hero-parallax-scale, 1.08))";
        }
        return;
      }

      const rect =
        stage.getBoundingClientRect();

      const viewportHeight =
        window.innerHeight || 1;

      /*
       * Positive progress means the hero is moving
       * upward through the viewport.
       */
      const progress = clamp(
        (
          viewportHeight / 2 -
          (rect.top + rect.height / 2)
        ) /
        (viewportHeight * .62),
        -1.25,
        1.25
      );

      /*
       * Four different movement speeds.
       *
       * DEPTH:
       * furthest away — smallest movement
       *
       * SECONDARY:
       * middle background layer
       *
       * PRIMARY:
       * main portrait
       *
       * ACCENT:
       * closest foreground layer — strongest movement
       */
      /*
       * Single-image background parallax.
       *
       * The background moves more slowly than the
       * foreground composition so the depth effect
       * stays subtle and editorial.
       */
      /*
       * Direct page-scroll background movement.
       *
       * This intentionally uses the hero's viewport position
       * rather than the portrait stage progress so the large
       * background image visibly moves whenever the page scrolls.
       */
      const heroTop =
        hero.getBoundingClientRect().top +
        window.scrollY;

      const scrollDistance =
        window.scrollY - heroTop;

      const backgroundY = clamp(
        scrollDistance * -0.18,
        -110,
        110
      );

      if (backgroundImage) {
        backgroundImage.style.transform =
          `translate3d(0, ${backgroundY.toFixed(2)}px, 0) ` +
          "scale(var(--hero-parallax-scale, 1.08))";
      }

      const depthY = progress * 18;
      const secondaryY = progress * -34;
      const primaryY = progress * -58;
      const accentY = progress * -88;

      const depthX = progress * -10;
      const secondaryX = progress * 16;
      const primaryX = progress * -6;
      const accentX = progress * 24;

      const depthRotate = progress * -0.55;
      const secondaryRotate = progress * 0.75;
      const primaryRotate = progress * -0.85;
      const accentRotate = progress * 1.15;

      /*
       * Direct transforms.
       *
       * This is intentionally NOT dependent on
       * CSS custom properties.
       */
      panels.depth.style.transform =
        `translate3d(${depthX.toFixed(2)}px, ` +
        `${depthY.toFixed(2)}px, -45px) ` +
        `rotateZ(${depthRotate.toFixed(2)}deg)`;

      panels.secondary.style.transform =
        `translate3d(${secondaryX.toFixed(2)}px, ` +
        `${secondaryY.toFixed(2)}px, 15px) ` +
        `rotateZ(${secondaryRotate.toFixed(2)}deg)`;

      panels.primary.style.transform =
        `translate3d(${primaryX.toFixed(2)}px, ` +
        `${primaryY.toFixed(2)}px, 70px) ` +
        `rotateZ(${primaryRotate.toFixed(2)}deg)`;

      panels.accent.style.transform =
        `translate3d(${accentX.toFixed(2)}px, ` +
        `${accentY.toFixed(2)}px, 125px) ` +
        `rotateZ(${accentRotate.toFixed(2)}deg)`;

      /*
       * Atmospheric light follows the composition.
       * The background remains black/navy with
       * champagne gold and restrained blue.
       */
      const lightX = clamp(
        68 + progress * 8,
        58,
        82
      );

      const lightY = clamp(
        32 + progress * 9,
        24,
        48
      );

      hero.style.setProperty(
        "--parallax-light-x",
        `${lightX}%`
      );

      hero.style.setProperty(
        "--parallax-light-y",
        `${lightY}%`
      );
    };

    const requestUpdate = () => {
      if (ticking) {
        return;
      }

      ticking = true;

      window.requestAnimationFrame(
        update
      );
    };

    window.addEventListener(
      "scroll",
      requestUpdate,
      { passive: true }
    );

    window.addEventListener(
      "resize",
      requestUpdate,
      { passive: true }
    );

    window.addEventListener(
      "pageshow",
      requestUpdate,
      { passive: true }
    );

    reducedMotion.addEventListener(
      "change",
      () => {
        if (reducedMotion.matches) {
          Object.values(panels).forEach(
            (panel) => {
              panel.style.transform = "none";
            }
          );

          if (backgroundImage) {
            backgroundImage.style.transform =
              "translate3d(0, 0, 0) scale(var(--hero-parallax-scale, 1.08))";
          }
        } else {
          requestUpdate();
        }
      }
    );

    requestUpdate();

    window.setTimeout(
      requestUpdate,
      100
    );

    window.setTimeout(
      requestUpdate,
      500
    );

    console.info(
      "R2: direct four-layer hero parallax active."
    );
  };

  if (
    document.readyState === "loading"
  ) {
    document.addEventListener(
      "DOMContentLoaded",
      initTrueHeroParallax,
      { once: true }
    );
  } else {
    initTrueHeroParallax();
  }
})();
