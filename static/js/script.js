/* =====================================================
   Arze - Main script (beginner-level, no fetch, no JSON)

   This file only handles small UI behaviors:
     1. Navbar background switch on scroll
     2. Mobile burger menu open/close
     3. Show / hide password button
     4. Map page filter chips (show/hide items by category)
     5. Admin dashboard sidebar (switch sections)
     6. Confirm dialog for destructive admin actions
     7. Inject the SVG logo into spans marked .js-logo
   ===================================================== */


/* ---------- 1. Navbar scroll state ---------- */
function initNavbar() {
  var nav = document.querySelector(".navbar");
  if (!nav) return;

  function paint() {
    if (window.scrollY > 30) {
      nav.classList.add("scrolled");
    } else if (!nav.classList.contains("menu-open")) {
      // Pages that opt-in (login, signup, account, admin) keep .scrolled
      // via a server-rendered class — we don't strip it here.
      if (!nav.dataset.keepScrolled) {
        nav.classList.remove("scrolled");
      }
    }
  }

  // Remember whether the server already applied .scrolled on load.
  if (nav.classList.contains("scrolled")) {
    nav.dataset.keepScrolled = "1";
  }

  paint();
  window.addEventListener("scroll", paint);
}


/* ---------- 2. Mobile burger menu ---------- */
function initMobileMenu() {
  var burger = document.getElementById("burger");
  var menu   = document.getElementById("mobile-menu");
  var nav    = document.querySelector(".navbar");
  if (!burger || !menu || !nav) return;

  burger.addEventListener("click", function () {
    var open = menu.classList.toggle("open");
    nav.classList.toggle("menu-open", open);
    burger.textContent = open ? "X" : "";
  });

  // Closing the menu when a link inside it is tapped
  var links = menu.querySelectorAll("a, button");
  for (var i = 0; i < links.length; i++) {
    links[i].addEventListener("click", function () {
      menu.classList.remove("open");
      nav.classList.remove("menu-open");
      burger.textContent = "";
    });
  }
}


/* ---------- 3. Show / Hide password ---------- */
function initPasswordToggles() {
  var buttons = document.querySelectorAll(".show-password-btn");
  for (var i = 0; i < buttons.length; i++) {
    var btn = buttons[i];
    btn.addEventListener("click", function (event) {
      var targetId = event.currentTarget.getAttribute("data-toggle-password");
      var input    = document.getElementById(targetId);
      if (!input) return;
      if (input.type === "password") {
        input.type = "text";
        event.currentTarget.textContent = "Hide";
      } else {
        input.type = "password";
        event.currentTarget.textContent = "Show";
      }
    });
  }
}


/* ---------- 4. Map page filter chips ---------- */
function initMapFilters() {
  var buttons = document.querySelectorAll(".map-filter-btn");
  if (buttons.length === 0) return;

  var items = document.querySelectorAll(".map-item");

  function applyFilter(name) {
    for (var i = 0; i < items.length; i++) {
      var type = items[i].getAttribute("data-type");
      if (name === "all" || type === name) {
        items[i].classList.remove("is-hidden");
      } else {
        items[i].classList.add("is-hidden");
      }
    }
  }

  for (var b = 0; b < buttons.length; b++) {
    buttons[b].addEventListener("click", function (event) {
      // Reset active state
      for (var k = 0; k < buttons.length; k++) {
        buttons[k].classList.remove("active");
      }
      event.currentTarget.classList.add("active");
      applyFilter(event.currentTarget.getAttribute("data-filter"));
    });
  }
}


/* ---------- 5. Admin sidebar (switch sections) ---------- */
function initAdminSidebar() {
  var links    = document.querySelectorAll(".sidebar-link");
  var sections = document.querySelectorAll(".admin-section");
  if (links.length === 0 || sections.length === 0) return;

  for (var i = 0; i < links.length; i++) {
    links[i].addEventListener("click", function (event) {
      var target = event.currentTarget.getAttribute("data-target");
      if (!target) return; // Plain link — let the browser navigate
      event.preventDefault();

      for (var k = 0; k < links.length; k++)    links[k].classList.remove("active");
      for (var s = 0; s < sections.length; s++) sections[s].classList.remove("active");

      event.currentTarget.classList.add("active");
      var section = document.getElementById(target);
      if (section) section.classList.add("active");
    });
  }
}


/* ---------- 6. Confirm dialog for delete buttons ---------- */
function initConfirmButtons() {
  var buttons = document.querySelectorAll("[data-confirm]");
  for (var i = 0; i < buttons.length; i++) {
    buttons[i].addEventListener("click", function (event) {
      var message = event.currentTarget.getAttribute("data-confirm");
      if (!confirm(message)) {
        event.preventDefault();
      }
    });
  }
}


/* ---------- 7. Inject the SVG logo ---------- */
var ARZE_LOGO_SVG =
  '<svg viewBox="0 0 64 64" aria-hidden="true">' +
    '<circle cx="32" cy="32" r="30" fill="#496634"/>' +
    '<path d="M32 12l7 12h-4l7 12h-4l8 14H18l8-14h-4l7-12h-4z" fill="#f5ecd9"/>' +
    '<rect x="29.5" y="50" width="5" height="8" fill="#f5ecd9"/>' +
  '</svg>';

function injectLogos() {
  var spans = document.querySelectorAll(".js-logo");
  for (var i = 0; i < spans.length; i++) {
    spans[i].innerHTML = ARZE_LOGO_SVG;
  }
}


/* ---------- Boot everything once the DOM is ready ---------- */
document.addEventListener("DOMContentLoaded", function () {
  initNavbar();
  initMobileMenu();
  initPasswordToggles();
  initMapFilters();
  initAdminSidebar();
  initConfirmButtons();
  injectLogos();
});
