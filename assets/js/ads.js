/* Travel Rules Wire — ad loader. Adsterra wired 5 Dec 2026 (site 6255170).
   page-top = 728x90 banner · page-bottom = 300x250 banner + Native banner
   (below content). Empty slots remove themselves — nothing shows.
   Per-placement invoke keys wired 11 Dec 2026 (9 Dec harvest 32674882/84/85): Native key was wrongly reused for banners before. */
window.ADS_CONFIG = {
  slots: {
    "page-top": "<script>atOptions={'key':'15f2b1dbf34fab526a3c6f8ff4bb8df0','format':'iframe','height':90,'width':728,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/15f2b1dbf34fab526a3c6f8ff4bb8df0/invoke.js\"></script>",
    "in-content": "<script>atOptions={'key':'acb89e0f17a6979cf5462f91f24099f5','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/acb89e0f17a6979cf5462f91f24099f5/invoke.js\"></script>",
    "page-bottom": "<script>atOptions={'key':'acb89e0f17a6979cf5462f91f24099f5','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/acb89e0f17a6979cf5462f91f24099f5/invoke.js\"></script><script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/f87d798c1350bb1a5e0ac176989fb765/invoke.js\"></script><div id=\"container-f87d798c1350bb1a5e0ac176989fb765\"></div>"
  }
};
(function () {
  var cfg = window.ADS_CONFIG || { slots: {} };
  function fill(slot) {
    var code = cfg.slots[slot.getAttribute("data-slot")];
    if (!code) return false;
    var label = document.createElement("div");
    label.className = "ad-label";
    label.textContent = "Advertisement";
    slot.appendChild(label);
    var box = document.createElement("div");
    box.innerHTML = code;
    slot.appendChild(box);
    /* Adsterra codes are script tags — re-run them so they execute */
    box.querySelectorAll("script").forEach(function (old) {
      var s = document.createElement("script");
      for (var i = 0; i < old.attributes.length; i++) {
        s.setAttribute(old.attributes[i].name, old.attributes[i].value);
      }
      s.textContent = old.textContent;
      old.replaceWith(s);
    });
    slot.classList.add("filled");
    return true;
  }
  function run() {
    document.querySelectorAll(".ad-slot[data-slot]").forEach(function (slot) {
      if (!fill(slot)) {
        /* No code yet: remove the empty slot so no blank box ever shows */
        setTimeout(function () { slot.remove(); }, 4500);
      }
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
