/* Travel Rules Wire — saved articles. localStorage only, on this device.
   Stores slug + title + url + category for each saved post. No accounts. */
(function () {
  var KEY = "trw-saved-articles";
  function load() {
    try { var v = JSON.parse(localStorage.getItem(KEY) || "[]"); return Array.isArray(v) ? v : []; }
    catch (e) { return []; }
  }
  function store(list) { try { localStorage.setItem(KEY, JSON.stringify(list)); } catch (e) {} }
  function isSaved(slug) { return load().some(function (x) { return x.slug === slug; }); }
  function paint() {
    document.querySelectorAll("[data-save]").forEach(function (btn) {
      var on = isSaved(btn.getAttribute("data-slug"));
      btn.textContent = on ? "Saved \u2713" : "Save";
      btn.setAttribute("aria-pressed", on ? "true" : "false");
      btn.classList.toggle("is-saved", on);
    });
  }
  function toggle(btn) {
    var slug = btn.getAttribute("data-slug");
    var list = load();
    if (isSaved(slug)) { list = list.filter(function (x) { return x.slug !== slug; }); }
    else {
      list.push({ slug: slug, title: btn.getAttribute("data-title") || slug,
                  url: btn.getAttribute("data-url") || ("/posts/" + slug + "/"),
                  category: btn.getAttribute("data-category") || "" });
    }
    store(list); paint(); renderSavedPage();
  }
  function esc(s) { var d = document.createElement("div"); d.textContent = s || ""; return d.innerHTML; }
  function renderSavedPage() {
    var listEl = document.getElementById("saved-list");
    if (!listEl) return;
    var empty = document.getElementById("saved-empty");
    var list = load();
    if (empty) empty.style.display = list.length ? "none" : "";
    listEl.innerHTML = list.map(function (x) {
      return '<article class="card panel post-card"><p class="p-date">' + esc(x.category) + '</p>' +
        '<h3><a href="' + esc(x.url) + '">' + esc(x.title) + '</a></h3>' +
        '<p><a href="' + esc(x.url) + '">Read the Wire post \u2192</a> ' +
        '<button type="button" class="save-btn" data-save data-slug="' + esc(x.slug) + '" data-title="' + esc(x.title) +
        '" data-url="' + esc(x.url) + '" data-category="' + esc(x.category) + '" aria-pressed="true">Saved \u2713</button></p></article>';
    }).join("");
    paint();
  }
  document.addEventListener("click", function (e) {
    var btn = e.target.closest ? e.target.closest("[data-save]") : null;
    if (btn) toggle(btn);
  });
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", function () { paint(); renderSavedPage(); }); }
  else { paint(); renderSavedPage(); }
})();
