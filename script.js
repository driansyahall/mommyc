(() => {
      "use strict";
      const rain = document.querySelector(".rain");
      if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
        const amount = window.matchMedia("(max-width: 600px)").matches ? 24 : 44;
        const symbols = ["♡", "♥", "✦", "✧", "☆"];
        const colors = ["#e9a1b9", "#f3b9cc", "#edafc7", "#e8bacd", "#f2c4d5"];
        const fragment = document.createDocumentFragment();
        for (let i = 0; i < amount; i++) {
          const particle = document.createElement("span");
          particle.className = "petal";
          particle.textContent = symbols[i % symbols.length];
          const duration = 10 + Math.random() * 11;
          particle.style.setProperty("--left", (Math.random() * 100).toFixed(2) + "%");
          particle.style.setProperty("--size", (11 + Math.random() * 12).toFixed(1) + "px");
          particle.style.setProperty("--color", colors[i % colors.length]);
          particle.style.setProperty("--angle", (-40 + Math.random() * 80).toFixed(0) + "deg");
          particle.style.setProperty("--drift", (-65 + Math.random() * 130).toFixed(0) + "px");
          particle.style.setProperty("--duration", duration.toFixed(2) + "s");
          particle.style.setProperty("--delay", (-Math.random() * duration).toFixed(2) + "s");
          particle.style.setProperty("--opacity", (.28 + Math.random() * .3).toFixed(2));
          fragment.appendChild(particle);
        }
        rain.appendChild(fragment);
      }
    })();
