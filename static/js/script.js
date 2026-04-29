/* global AOS */

function qs(sel, root = document) {
  return root.querySelector(sel);
}
function qsa(sel, root = document) {
  return Array.from(root.querySelectorAll(sel));
}

function setNavbarSolid(on) {
  const navbar = qs("#navbar");
  if (!navbar) return;
  navbar.classList.toggle("navbar-solid", on);
}

function initNavbar() {
  const toggle = qs("#navToggle");
  const links = qs("#navLinks");
  if (!toggle || !links) return;

  const closeMenu = () => {
    links.classList.remove("open");
    toggle.setAttribute("aria-expanded", "false");
  };

  toggle.addEventListener("click", () => {
    const open = links.classList.toggle("open");
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
  });

  qsa("#navLinks a").forEach((a) => {
    a.addEventListener("click", () => closeMenu());
  });

  window.addEventListener("scroll", () => {
    setNavbarSolid(window.scrollY > 24);
  });
  setNavbarSolid(window.scrollY > 24);
}

function initSmoothAnchors() {
  qsa('a[href^="#"]').forEach((a) => {
    a.addEventListener("click", (e) => {
      const href = a.getAttribute("href");
      if (!href || href === "#") return;
      const target = qs(href);
      if (!target) return;
      e.preventDefault();
      target.scrollIntoView({ behavior: "smooth", block: "start" });
      history.replaceState(null, "", href);
    });
  });
}

function initVideoModal() {
  const modal = qs("#videoModal");
  const frame = qs("#videoFrame");
  const playBtn = qs("#playBtn");
  const closeBtn = qs("#modalClose");
  if (!modal || !frame || !playBtn || !closeBtn) return;

  const videoId = "tAGnKpE4NCI"; // YouTube demo (replace anytime)

  const open = () => {
    modal.classList.add("open");
    modal.setAttribute("aria-hidden", "false");
    frame.src = `https://www.youtube.com/embed/${videoId}?autoplay=1&mute=1&rel=0`;
    document.body.classList.add("no-scroll");
  };

  const close = () => {
    modal.classList.remove("open");
    modal.setAttribute("aria-hidden", "true");
    frame.src = "";
    document.body.classList.remove("no-scroll");
  };

  playBtn.addEventListener("click", open);
  closeBtn.addEventListener("click", close);
  modal.addEventListener("click", (e) => {
    const t = e.target;
    if (t && t.getAttribute && t.getAttribute("data-close-modal") === "true") close();
  });
  window.addEventListener("keydown", (e) => {
    if (e.key === "Escape") close();
  });
}

async function startCheckout() {
  const body = {};

  const emailInput = qs('input[name="email"]');
  const nameInput = qs('input[name="name"]');
  if (emailInput?.value) body.email = emailInput.value.trim();
  if (nameInput?.value) body.name = nameInput.value.trim();

  const res = await fetch("/create-checkout-session", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });

  const data = await res.json().catch(() => ({}));
  if (!res.ok || !data.url) {
    const msg = data?.error || "Unable to start checkout.";
    alert(msg);
    return;
  }
  window.location.href = data.url;
}

function initCheckoutButtons() {
  const ids = ["#joinNowBtn", "#joinNowBtn2", "#joinFromBookBtn"];
  ids.forEach((id) => {
    const btn = qs(id);
    if (!btn) return;
    btn.addEventListener("click", () => startCheckout());
  });
}

function initAOS() {
  if (typeof AOS === "undefined") return;
  AOS.init({
    duration: 800,
    easing: "ease-out-cubic",
    once: true,
    offset: 90,
  });
}

document.addEventListener("DOMContentLoaded", () => {
  initNavbar();
  initSmoothAnchors();
  initVideoModal();
  initCheckoutButtons();
  initAOS();
});

