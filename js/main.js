/* ==========================================================
   CINELAD — site scripts (no libraries, ~5 KB)
   ========================================================== */

/* ---------- 1. EDIT YOUR CONTENT HERE ---------- */

// Portfolio: add a YouTube video ID (the part after "watch?v=" or "shorts/").
const WORK = [
  { id: "MTbjsB1zDog", title: "Cinelad Short 1",     tag: "Reel" },
  { id: "xkUJaPKz3us", title: "Viral Short Content", tag: "Viral campaign" },
  { id: "2mKusUywrlA", title: "Social Media Short",  tag: "UGC" },
];

// Client logos: put files in assets/clients/. If a file is missing,
// the site tries the old cinelad.com path, then shows the brand name.
const CLIENTS = [
  ["Honda", "honda.png"], ["Samsung", "samsung.png"], ["Maruti Suzuki", "maruti.jpg"],
  ["HCL TBI", "hcl.png"], ["Itel Mobile", "itel.jpg"], ["Rajputana Customs", "rajputana.png"],
  ["Piaggio", "piaggio.png"], ["IDBI Federal", "idbi.avif"],
];

const PHONE = "919899591626";
const EMAIL = "info.cinelad@gmail.com";

/* ---------- 2. THEME ---------- */
const root = document.documentElement;
const themeWrap = document.getElementById("theme");
const themeBtn = document.getElementById("themeBtn");
const themeColors = { noir: "#070707", ivory: "#f7f4ef", mono: "#000000", paper: "#ffffff" };

function setTheme(name) {
  root.setAttribute("data-theme", name);
  try { localStorage.setItem("cinelad-theme", name); } catch (e) {}
  document.querySelector('meta[name="theme-color"]').setAttribute("content", themeColors[name]);
  document.querySelectorAll("[data-set-theme]").forEach(b =>
    b.setAttribute("aria-checked", b.dataset.setTheme === name));
}
setTheme(root.getAttribute("data-theme") || "noir");

themeBtn.addEventListener("click", e => {
  e.stopPropagation();
  const open = themeWrap.classList.toggle("is-open");
  themeBtn.setAttribute("aria-expanded", open);
});
document.querySelectorAll("[data-set-theme]").forEach(b =>
  b.addEventListener("click", () => { setTheme(b.dataset.setTheme); themeWrap.classList.remove("is-open"); }));
document.addEventListener("click", e => { if (!themeWrap.contains(e.target)) themeWrap.classList.remove("is-open"); });

/* ---------- 3. NAV ---------- */
const nav = document.getElementById("nav");
const burger = document.getElementById("burger");
const bar = document.querySelector(".actionbar");

function onScroll() {
  const y = window.scrollY;
  nav.classList.toggle("is-scrolled", y > 20);
  bar.classList.toggle("show", y > 600);
}
window.addEventListener("scroll", onScroll, { passive: true });
onScroll();

burger.addEventListener("click", () => {
  const open = nav.classList.toggle("menu-open");
  burger.setAttribute("aria-expanded", open);
});
document.querySelectorAll(".mobile a").forEach(a =>
  a.addEventListener("click", () => { nav.classList.remove("menu-open"); burger.setAttribute("aria-expanded", false); }));

/* ---------- 4. CLIENT LOGOS ---------- */
const track = document.getElementById("logoTrack");
function logoTile([name, file]) {
  const tile = document.createElement("div");
  tile.className = "logo-tile";
  const img = new Image();
  img.alt = name + " logo";
  img.loading = "lazy";
  img.decoding = "async";
  const sources = ["assets/clients/" + file, "https://www.cinelad.com/images/clients/" + file];
  let i = 0;
  img.onerror = () => {
    i++;
    if (i < sources.length) img.src = sources[i];
    else { tile.innerHTML = ""; const s = document.createElement("span"); s.textContent = name; tile.appendChild(s); }
  };
  img.src = sources[0];
  tile.appendChild(img);
  return tile;
}
// Two copies for a seamless loop
[...CLIENTS, ...CLIENTS].forEach((c, idx) => {
  const t = logoTile(c);
  if (idx >= CLIENTS.length) t.setAttribute("aria-hidden", "true");
  track.appendChild(t);
});

/* ---------- 5. WORK GRID ---------- */
const grid = document.getElementById("workGrid");
WORK.forEach(w => {
  const b = document.createElement("button");
  b.className = "reel reveal";
  b.dataset.video = w.id;
  b.setAttribute("aria-label", "Play: " + w.title);
  b.innerHTML =
    `<img src="https://i.ytimg.com/vi/${w.id}/hqdefault.jpg" alt="" loading="lazy" decoding="async" width="480" height="360">
     <span class="reel__play"></span>
     <span class="reel__meta"><span class="reel__tag">${w.tag}</span><span class="reel__title">${w.title}</span></span>`;
  grid.appendChild(b);
});
// Closing card: invites the visitor to be next
const cta = document.createElement("a");
cta.href = "#contact";
cta.className = "reel reel--cta reveal";
cta.innerHTML = `<span class="reel--cta__in"><span class="eyebrow">Your brand</span><span class="reel--cta__big">could be <em>next.</em></span><span class="btn btn--accent btn--sm">Start a project →</span></span>`;
grid.appendChild(cta);

/* ---------- 6. VIDEO LIGHTBOX ---------- */
const lb = document.getElementById("lightbox");
const lbFrame = document.getElementById("lbFrame");
let lastFocus = null;

function openVideo(id) {
  lastFocus = document.activeElement;
  lbFrame.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${id}?autoplay=1&rel=0&playsinline=1&modestbranding=1"
    title="Cinelad video" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>`;
  lb.hidden = false;
  document.body.style.overflow = "hidden";
  document.getElementById("lbClose").focus();
}
function closeVideo() {
  lb.hidden = true;
  lbFrame.innerHTML = "";
  document.body.style.overflow = "";
  if (lastFocus) lastFocus.focus();
}
document.addEventListener("click", e => {
  const t = e.target.closest("[data-video]");
  if (t) openVideo(t.dataset.video);
});
document.getElementById("lbClose").addEventListener("click", closeVideo);
lb.addEventListener("click", e => { if (e.target === lb) closeVideo(); });
document.addEventListener("keydown", e => {
  if (e.key === "Escape") { if (!lb.hidden) closeVideo(); themeWrap.classList.remove("is-open"); }
});

/* ---------- 7. REVEAL + COUNTERS ---------- */
const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

function countUp(el) {
  const end = +el.dataset.count;
  if (reduce) { el.textContent = end; return; }
  const dur = 1400, t0 = performance.now();
  const step = t => {
    const p = Math.min((t - t0) / dur, 1);
    el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3)));
    if (p < 1) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
}

if ("IntersectionObserver" in window) {
  const io = new IntersectionObserver(entries => {
    entries.forEach(en => {
      if (!en.isIntersecting) return;
      en.target.classList.add("in");
      const n = en.target.querySelector("[data-count]");
      if (n) countUp(n);
      io.unobserve(en.target);
    });
  }, { threshold: 0.15, rootMargin: "0px 0px -40px 0px" });
  if (!reduce) document.querySelectorAll("[data-count]").forEach(el => el.textContent = "0");
  document.querySelectorAll(".reveal").forEach((el, i) => {
    el.style.transitionDelay = (i % 4) * 80 + "ms";
    io.observe(el);
  });
} else {
  document.querySelectorAll(".reveal").forEach(el => el.classList.add("in"));
  document.querySelectorAll("[data-count]").forEach(el => el.textContent = el.dataset.count);
}

/* ---------- 8. PACKAGE PRESELECT ---------- */
const pkg = document.getElementById("pkg");
document.querySelectorAll("[data-package]").forEach(a =>
  a.addEventListener("click", () => {
    const want = a.dataset.package;
    [...pkg.options].forEach(o => { if (o.text === want) pkg.value = o.value; });
  }));

/* ---------- 9. CONTACT FORM → WhatsApp / Email ---------- */
const form = document.getElementById("form");
const err = document.getElementById("formErr");
let via = "whatsapp";
form.querySelectorAll("[data-via]").forEach(b => b.addEventListener("click", () => { via = b.dataset.via; }));

form.addEventListener("submit", e => {
  e.preventDefault();
  const f = Object.fromEntries(new FormData(form));
  const bad = [];
  form.querySelectorAll("[required]").forEach(i => {
    const ok = i.value.trim().length > 1;
    i.classList.toggle("is-bad", !ok);
    if (!ok) bad.push(i);
  });
  if (bad.length) { err.textContent = "Please add your name and phone number so we can reach you."; bad[0].focus(); return; }
  err.textContent = "";

  const lines = [
    "Hi Cinelad, I'd like to discuss content for my brand.",
    "",
    "Name: " + f.name,
    f.brand ? "Brand: " + f.brand : "",
    "Phone: " + f.phone,
    f.email ? "Email: " + f.email : "",
    "Interested in: " + f.package,
    f.msg ? "Goal: " + f.msg : "",
  ].filter((l, i) => l || i === 1).join("\n");

  if (via === "email") {
    location.href = `mailto:${EMAIL}?subject=${encodeURIComponent("New project enquiry — " + (f.brand || f.name))}&body=${encodeURIComponent(lines)}`;
  } else {
    window.open(`https://wa.me/${PHONE}?text=${encodeURIComponent(lines)}`, "_blank", "noopener");
  }
});

/* ---------- 10. MISC ---------- */
document.getElementById("year").textContent = new Date().getFullYear();
