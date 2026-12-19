/* =====================================================================
   CINELAD — site scripts (vanilla JS, no libraries)
   ===================================================================== */

/* ---------- 1. YOUR CONTENT: edit these lists ---------- */

// Portfolio. "id" = the YouTube video ID (after watch?v= or shorts/).
// "cat" is used by the filter on the Work page: reels | ugc | campaigns
const WORK = [
  { id: "MTbjsB1zDog", title: "Cinelad Short 1",     tag: "Reel",           cat: "reels" },
  { id: "xkUJaPKz3us", title: "Viral Short Content", tag: "Viral campaign", cat: "campaigns" },
  { id: "2mKusUywrlA", title: "Social Media Short",  tag: "UGC",            cat: "ugc" },
];

// Client logos live in assets/clients/. Missing files fall back to the
// old cinelad.com path, then to the brand name.
const CLIENTS = [
  ["Honda", "honda.png"], ["Samsung", "samsung.png"], ["Maruti Suzuki", "maruti.jpg"],
  ["HCL TBI", "hcl.png"], ["Itel Mobile", "itel.jpg"], ["Rajputana Customs", "rajputana.png"],
  ["Piaggio", "piaggio.png"], ["IDBI Federal", "idbi.avif"],
];

const PHONE = "919899591626";
const EMAIL = "info.cinelad@gmail.com";

/* ---------- helpers ---------- */
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
const thumb = id => `https://i.ytimg.com/vi/${id}/hqdefault.jpg`;
const ICON_PLAY = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg>';
const ICON_EYE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>';

/* ---------- 2. THEME ---------- */
const root = document.documentElement;
const themeColors = { noir: "#050505", ivory: "#f8f5f0", mono: "#000000", paper: "#ffffff" };
function setTheme(name) {
  root.dataset.theme = name;
  try { localStorage.setItem("cinelad-theme", name); } catch (e) {}
  const m = $('meta[name="theme-color"]'); if (m) m.content = themeColors[name];
  $$("[data-set-theme]").forEach(b => b.setAttribute("aria-checked", b.dataset.setTheme === name));
}
setTheme(root.dataset.theme || "noir");
const themeWrap = $("#theme");
if (themeWrap) {
  $("#themeBtn").addEventListener("click", e => {
    e.stopPropagation();
    $("#themeBtn").setAttribute("aria-expanded", themeWrap.classList.toggle("is-open"));
  });
  $$("[data-set-theme]").forEach(b => b.addEventListener("click", () => { setTheme(b.dataset.setTheme); themeWrap.classList.remove("is-open"); }));
  document.addEventListener("click", e => { if (!themeWrap.contains(e.target)) themeWrap.classList.remove("is-open"); });
}

/* ---------- 3. NAV, progress bar, action bar ---------- */
const nav = $("#nav"), bar = $(".actionbar"), prog = $(".progress"), burger = $("#burger");
function onScroll() {
  const y = scrollY, h = document.documentElement.scrollHeight - innerHeight;
  nav.classList.toggle("is-scrolled", y > 20);
  if (bar) bar.classList.toggle("show", y > 500);
  if (prog) prog.style.setProperty("--p", h > 0 ? y / h : 0);
  timelineProgress();
}
addEventListener("scroll", onScroll, { passive: true });
burger.addEventListener("click", () => burger.setAttribute("aria-expanded", nav.classList.toggle("menu-open")));
$$(".mobile a").forEach(a => a.addEventListener("click", () => nav.classList.remove("menu-open")));

/* ---------- 4. Cursor glow + card spotlight ---------- */
const glow = $(".cursor-glow");
if (glow && !reduce && matchMedia("(hover:hover)").matches) {
  addEventListener("pointermove", e => {
    glow.style.setProperty("--cx", e.clientX + "px");
    glow.style.setProperty("--cy", e.clientY + "px");
  }, { passive: true });
}
$$(".card").forEach(c => c.addEventListener("pointermove", e => {
  const r = c.getBoundingClientRect();
  c.style.setProperty("--mx", e.clientX - r.left + "px");
  c.style.setProperty("--my", e.clientY - r.top + "px");
}));

/* ---------- 5. Client logos ---------- */
function logoTile([name, file], hidden) {
  const tile = document.createElement("div");
  tile.className = "logo-tile";
  if (hidden) tile.setAttribute("aria-hidden", "true");
  const img = new Image();
  img.alt = name; img.loading = "lazy"; img.decoding = "async";
  const src = ["assets/clients/" + file, "https://www.cinelad.com/images/clients/" + file];
  let i = 0;
  img.onerror = () => {
    if (++i < src.length) img.src = src[i];
    else { tile.textContent = ""; const s = document.createElement("span"); s.textContent = name; tile.appendChild(s); }
  };
  img.src = src[0];
  tile.appendChild(img);
  return tile;
}
$$("[data-logos]").forEach(track => {
  [...CLIENTS, ...CLIENTS].forEach((c, n) => track.appendChild(logoTile(c, n >= CLIENTS.length)));
});

/* ---------- 6. Reels grids ---------- */
$$("[data-reels]").forEach(grid => {
  const limit = +grid.dataset.limit || WORK.length;
  WORK.slice(0, limit).forEach(w => {
    const b = document.createElement("button");
    b.className = "reel reveal";
    b.dataset.video = w.id;
    b.dataset.cat = w.cat;
    b.setAttribute("aria-label", "Play: " + w.title);
    b.innerHTML = `<img src="${thumb(w.id)}" alt="" loading="lazy" decoding="async" width="480" height="360">
      <span class="reel__top">${ICON_EYE} Watch</span>
      <span class="reel__play"></span>
      <span class="reel__meta"><span class="reel__tag">${w.tag}</span><span class="reel__title">${w.title}</span></span>`;
    grid.appendChild(b);
  });
  if (grid.dataset.cta !== "off") {
    const a = document.createElement("a");
    a.href = "contact.html";
    a.className = "reel reel--cta reveal";
    a.innerHTML = `<span class="reel--cta__in"><span class="eyebrow" style="margin:0">Your brand</span><span class="reel--cta__big">could be <span class="serif red">next.</span></span><span class="btn btn--accent btn--sm">Start a project →</span></span>`;
    grid.appendChild(a);
  }
});

// Work page filters
$$(".filters button").forEach(btn => btn.addEventListener("click", () => {
  $$(".filters button").forEach(b => b.classList.toggle("on", b === btn));
  const f = btn.dataset.filter;
  $$("[data-reels] .reel[data-cat]").forEach(r => r.classList.toggle("hide", f !== "all" && r.dataset.cat !== f));
}));

/* ---------- 7. Video lightbox ---------- */
const lb = $("#lightbox"), lbFrame = $("#lbFrame");
let lastFocus = null;
function openVideo(id) {
  lastFocus = document.activeElement;
  lbFrame.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${id}?autoplay=1&rel=0&playsinline=1&modestbranding=1" title="Cinelad video" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>`;
  lb.hidden = false; document.body.style.overflow = "hidden"; $("#lbClose").focus();
}
function closeVideo() { lb.hidden = true; lbFrame.innerHTML = ""; document.body.style.overflow = ""; if (lastFocus) lastFocus.focus(); }
document.addEventListener("click", e => { const t = e.target.closest("[data-video]"); if (t) openVideo(t.dataset.video); });
$("#lbClose").addEventListener("click", closeVideo);
lb.addEventListener("click", e => { if (e.target === lb) closeVideo(); });
addEventListener("keydown", e => { if (e.key === "Escape") { if (!lb.hidden) closeVideo(); themeWrap && themeWrap.classList.remove("is-open"); nav.classList.remove("menu-open"); } });

/* ---------- 8. Split headline words ---------- */
$$(".split-words").forEach(el => {
  let i = 0;
  const walk = node => {
    [...node.childNodes].forEach(n => {
      if (n.nodeType === 3) {
        const frag = document.createDocumentFragment();
        n.textContent.split(/(\s+)/).forEach(part => {
          if (!part) return;
          if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
          const w = document.createElement("span"); w.className = "w";
          const s = document.createElement("span"); s.textContent = part; s.style.setProperty("--i", i++);
          w.appendChild(s); frag.appendChild(w);
        });
        n.replaceWith(frag);
      } else if (n.nodeType === 1 && !n.classList.contains("rotator")) {
        if (n.classList.contains("neon") || n.classList.contains("serif")) {
          const w = document.createElement("span"); w.className = "w";
          n.style.setProperty("--i", i++); n.replaceWith(w); w.appendChild(n);
          n.style.transition = "transform .9s var(--ease)"; n.style.transitionDelay = `calc(${n.style.getPropertyValue("--i")}*60ms)`;
          n.classList.add("w-inner");
        } else walk(n);
      }
    });
  };
  walk(el);
});

/* ---------- 9. Reveal + counters ---------- */
function countUp(el) {
  const end = +el.dataset.count, dec = +(el.dataset.dec || 0);
  const fmt = v => dec ? v.toFixed(dec) : Math.round(v).toLocaleString("en-IN");
  if (reduce) { el.textContent = fmt(end); return; }
  const t0 = performance.now(), dur = 1800;
  const step = t => { const p = Math.min((t - t0) / dur, 1); el.textContent = fmt(end * (1 - Math.pow(1 - p, 4))); if (p < 1) requestAnimationFrame(step); };
  requestAnimationFrame(step);
}
const revealSel = ".reveal,.reveal-l,.reveal-r,.split-words,[data-io]";
if ("IntersectionObserver" in window) {
  if (!reduce) $$("[data-count]").forEach(el => el.textContent = "0");
  const io = new IntersectionObserver(entries => entries.forEach(en => {
    if (!en.isIntersecting) return;
    en.target.classList.add("in");
    $$("[data-count]", en.target).concat(en.target.matches("[data-count]") ? [en.target] : []).forEach(countUp);
    io.unobserve(en.target);
  }), { threshold: .15, rootMargin: "0px 0px -50px 0px" });
  const groups = new Map();
  $$(revealSel).forEach(el => {
    const p = el.parentElement; const n = groups.get(p) || 0; groups.set(p, n + 1);
    if (!el.classList.contains("split-words")) el.style.transitionDelay = (n % 6) * 90 + "ms";
    io.observe(el);
  });
  // Elements added later (reels)
  window.__io = io;
} else $$(revealSel).forEach(el => el.classList.add("in"));
// split-words inner neon/serif spans
const sw = document.createElement("style");
sw.textContent = ".split-words .w>.w-inner{transform:translateY(105%)}.split-words.in .w>.w-inner{transform:none}@media (prefers-reduced-motion:reduce){.split-words .w>.w-inner{transform:none}}";
document.head.appendChild(sw);

/* ---------- 10. Hero word rotator ---------- */
$$(".rotator").forEach(r => {
  const words = $$("span", r); let i = 0;
  words[0].classList.add("on");
  if (reduce || words.length < 2) return;
  setInterval(() => {
    const cur = words[i]; cur.classList.remove("on"); cur.classList.add("out");
    setTimeout(() => cur.classList.remove("out"), 700);
    i = (i + 1) % words.length; words[i].classList.add("on");
  }, 2600);
});

/* ---------- 11. Floating hearts + live counters on phones ---------- */
$$(".hearts").forEach(h => {
  if (reduce) return;
  const em = ["❤️", "🔥", "😍", "👏", "❤️"];
  setInterval(() => {
    if (document.hidden) return;
    const i = document.createElement("i");
    i.textContent = em[Math.floor(Math.random() * em.length)];
    i.style.setProperty("--dx", (Math.random() * 60 - 30) + "px");
    h.appendChild(i); setTimeout(() => i.remove(), 2700);
  }, 650);
});
$$("[data-tick]").forEach(el => {
  let v = +el.dataset.tick;
  const fmt = n => n >= 1e6 ? (n / 1e6).toFixed(1) + "M" : n >= 1e3 ? (n / 1e3).toFixed(1) + "K" : n;
  el.textContent = fmt(v);
  if (reduce) return;
  setInterval(() => { v += Math.floor(Math.random() * (+el.dataset.step || 40)); el.textContent = fmt(v); }, 900);
});

/* ---------- 12. Process timeline ---------- */
function timelineProgress() {
  $$(".timeline").forEach(t => {
    const r = t.getBoundingClientRect();
    const p = Math.min(Math.max((innerHeight * .75 - r.top) / (r.height + innerHeight * .25), 0), 1);
    t.style.setProperty("--tl", p);
    const steps = $$(".tstep", t);
    steps.forEach((s, i) => s.classList.toggle("lit", p >= (i + .3) / steps.length || p >= .98));
    const rail = $(".timeline__rail i", t); if (rail) rail.style.transform = `scaleX(${p})`;
  });
}
onScroll();

/* ---------- 13. Plan finder ---------- */
const finder = $("#finder");
if (finder) {
  const qs = $$(".finder__q", finder), dots = $$(".finder__steps i", finder), score = [];
  const plans = {
    starter: { name: "Starter — 5 Reels", price: "₹1,50,000", why: "A focused burst of content to test what works for your brand.", val: "5 Reels — ₹1,50,000" },
    growth:  { name: "Growth — 15 Reels", price: "₹4,00,000", why: "Our most popular plan: enough volume to build momentum, with analytics and VFX.", val: "15 Reels — ₹4,00,000" },
    scale:   { name: "Scale — 30 Reels", price: "₹7,00,000", why: "A reel a day for a month, with a full 30-day content strategy behind it.", val: "30 Reels — ₹7,00,000" },
  };
  let step = 0;
  const show = n => { qs.forEach((q, i) => q.classList.toggle("on", i === n)); dots.forEach((d, i) => d.classList.toggle("on", i <= n)); };
  $$(".opt", finder).forEach(o => o.addEventListener("click", () => {
    score[step] = +o.dataset.v; step++;
    if (step < qs.length) return show(step);
    const total = score.reduce((a, b) => a + b, 0);
    const pick = total <= 3 ? "starter" : total <= 6 ? "growth" : "scale";
    const p = plans[pick];
    qs.forEach(q => q.classList.remove("on")); dots.forEach(d => d.classList.add("on"));
    const res = $(".finder__result", finder);
    $("[data-r-name]", res).textContent = p.name;
    $("[data-r-price]", res).textContent = p.price;
    $("[data-r-why]", res).textContent = p.why;
    $("[data-r-book]", res).href = "contact.html?plan=" + encodeURIComponent(p.val);
    res.classList.add("on");
  }));
  const again = $("[data-r-again]", finder);
  if (again) again.addEventListener("click", () => { step = 0; score.length = 0; $(".finder__result", finder).classList.remove("on"); show(0); });
}

/* ---------- 14. Contact form → WhatsApp / Email ---------- */
const form = $("#form");
if (form) {
  const want = new URLSearchParams(location.search).get("plan");
  if (want) $$('input[name="package"]', form).forEach(r => { if (r.value === want) r.checked = true; });
  let via = "whatsapp";
  $$("[data-via]", form).forEach(b => b.addEventListener("click", () => via = b.dataset.via));
  form.addEventListener("submit", e => {
    e.preventDefault();
    const f = Object.fromEntries(new FormData(form)), err = $("#formErr");
    const bad = $$("[required]", form).filter(i => { const ok = i.value.trim().length > 1; i.classList.toggle("is-bad", !ok); return !ok; });
    if (bad.length) { err.textContent = "Please add your name and phone number so we can reach you."; bad[0].focus(); return; }
    err.textContent = "";
    const msg = ["Hi Cinelad, I'd like to discuss content for my brand.", "",
      "Name: " + f.name, f.brand && "Brand: " + f.brand, "Phone: " + f.phone, f.email && "Email: " + f.email,
      "Package: " + (f.package || "Not sure yet"), f.msg && "Goal: " + f.msg].filter(l => l !== undefined && l !== "" || l === "").filter(Boolean).join("\n");
    if (via === "email") location.href = `mailto:${EMAIL}?subject=${encodeURIComponent("New project enquiry — " + (f.brand || f.name))}&body=${encodeURIComponent(msg)}`;
    else window.open(`https://wa.me/${PHONE}?text=${encodeURIComponent(msg)}`, "_blank", "noopener");
  });
}

/* ---------- 15. Misc ---------- */
$$("[data-year]").forEach(el => el.textContent = new Date().getFullYear());
