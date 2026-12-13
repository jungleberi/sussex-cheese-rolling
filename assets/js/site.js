/* Sussex Cheese Rolling Society — progressive enhancement.
   No tracking, no network requests, no dependencies. */

(function () {
  "use strict";

  var navToggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  var navLabel = navToggle ? navToggle.querySelector(".nav-toggle-label") : null;

  function closeNav() {
    if (!nav || !navToggle) return;
    nav.classList.remove("is-open");
    navToggle.setAttribute("aria-expanded", "false");
    if (navLabel) navLabel.textContent = "Menu";
    document.body.classList.remove("nav-open");
  }

  if (navToggle && nav) {
    navToggle.addEventListener("click", function () {
      var isOpen = nav.classList.toggle("is-open");
      navToggle.setAttribute("aria-expanded", String(isOpen));
      if (navLabel) navLabel.textContent = isOpen ? "Close" : "Menu";
      document.body.classList.toggle("nav-open", isOpen);
    });

    nav.addEventListener("click", function (event) {
      if (event.target.closest("a")) closeNav();
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") closeNav();
    });

    window.addEventListener("resize", function () {
      if (window.innerWidth > 860) closeNav();
    });
  }

  /* Mark the current section in the nav even if the page forgot to. */
  var path = window.location.pathname.replace(/\/index\.html$/, "/");
  document.querySelectorAll(".site-nav a[href]").forEach(function (link) {
    var href = link.getAttribute("href");
    if (!href || href.indexOf("http") === 0) return;
    var clean = href.replace(/\/index\.html$/, "/");
    if (clean === path) link.setAttribute("aria-current", "page");
  });

  /* Register form: composes a mailto draft, never posts to a server. */
  var form = document.querySelector("[data-register-form]");
  if (form) {
    var submit = form.querySelector("[data-submit]");
    var status = form.querySelector("[data-form-status]");
    var email = (form.getAttribute("data-society-email") || "").trim();
    var hasEmail = email.length > 0;

    if (submit) {
      submit.disabled = !hasEmail;
      submit.textContent = hasEmail ? "Open email draft ↗" : "Email register opens soon";
    }

    if (form.elements.interest) {
      var params = new URLSearchParams(window.location.search);
      var role = (params.get("role") || "").toLowerCase();
      var map = {
        volunteer: "Volunteering",
        committee: "Joining the committee",
        watch: "Watching",
        spectator: "Watching",
        sponsor: "Sponsoring",
        compete: "Taking part",
        "taking-part": "Taking part"
      };
      if (map[role]) form.elements.interest.value = map[role];
    }

    form.addEventListener("submit", function (event) {
      if (!hasEmail) {
        event.preventDefault();
        if (status) {
          status.className = "form-status form-status--error is-visible";
          status.textContent = "The society inbox is still being set up. Please use the GitHub registration link above, or check back soon.";
        }
        return;
      }

      event.preventDefault();

      if (!form.reportValidity()) return;

      var name = (form.elements.name.value || "").trim();
      var sender = (form.elements.email.value || "").trim();
      var interest = form.elements.interest.value;
      var message = (form.elements.message.value || "").trim();

      var subject = "Register interest — " + (name || "Sussex Cheese Rolling Society");
      var body = [
        "Name: " + name,
        "Email: " + sender,
        "Interest: " + interest,
        "",
        "Message:",
        message || "(none)",
        "",
        "Consent: yes — contact me about the Sussex Cheese Rolling Society."
      ].join("\n");

      if (status) {
        status.className = "form-status is-visible";
        status.textContent = "Opening your email app. Nothing is sent until you press send.";
      }

      window.location.href = "mailto:" + email +
        "?subject=" + encodeURIComponent(subject) +
        "&body=" + encodeURIComponent(body);
    });
  }
})();
