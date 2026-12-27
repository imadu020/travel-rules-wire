/* Travel Rules Wire — vanilla JS matching Figma prototype (TravelWire.tsx / wire-data.ts) */
(function () {
  'use strict';

  var CHECKED_RECENT = '27 Dec 2026';
  var CHECKED_OLDER = '5 Dec 2026';
  var ETIAS_LINE = 'Not live \u00B7 Planned Apr\u2013Jun 2027 \u00B7 \u20AC20 \u00B7 Nothing to pay today';

  /* 16 systems from wire-data.ts. domain = display domain; hosts = exact official hostnames. */
  var SYSTEMS = [
    { id: 'etias', name: 'ETIAS', region: 'European Union', code: 'EU', fee: '\u20AC20', validity: 'Up to 3 years', stay: '90 days / 180 days', status: 'Not live', url: 'https://travel-europe.europa.eu/etias_en', domain: 'travel-europe.europa.eu', hosts: ['travel-europe.europa.eu'], checked: CHECKED_RECENT, keywords: [['etias']] },
    { id: 'ees', name: 'EES', region: 'European Union', code: 'EU', fee: 'Free', validity: 'At the border', stay: '90 days / 180 days', status: 'Free', url: 'https://travel-europe.europa.eu/ees_en', domain: 'travel-europe.europa.eu', hosts: ['travel-europe.europa.eu'], checked: CHECKED_OLDER, keywords: [['ees']] },
    { id: 'uk-eta', name: 'UK ETA', region: 'United Kingdom', code: 'GB', fee: '\u00A320', validity: 'Up to 2 years', stay: 'Usually 6 months', status: 'Live', url: 'https://www.gov.uk/guidance/apply-for-an-electronic-travel-authorisation-eta', domain: 'gov.uk', hosts: ['gov.uk', 'www.gov.uk'], checked: CHECKED_RECENT, keywords: [['uk', 'eta'], ['uketa'], ['travel', 'eta']] },
    { id: 'esta', name: 'ESTA', region: 'United States', code: 'US', fee: '$40.62', validity: 'Up to 2 years', stay: '90 days', status: 'Live', url: 'https://esta.cbp.dhs.gov/', domain: 'esta.cbp.dhs.gov', hosts: ['esta.cbp.dhs.gov'], checked: CHECKED_RECENT, keywords: [['esta']] },
    { id: 'k-eta', name: 'K-ETA', region: 'South Korea', code: 'KR', fee: '\u20A910,000', validity: 'Up to 3 years', stay: 'By nationality', status: 'Live', url: 'https://www.k-eta.go.kr/', domain: 'k-eta.go.kr', hosts: ['k-eta.go.kr', 'www.k-eta.go.kr'], checked: CHECKED_RECENT, keywords: [['k', 'eta'], ['keta']] },
    { id: 'tdac', name: 'TDAC', region: 'Thailand', code: 'TH', fee: 'Free', validity: 'Single arrival', stay: 'Per entry permission', status: 'Free', url: 'https://tdac.immigration.go.th/', domain: 'tdac.immigration.go.th', hosts: ['tdac.immigration.go.th'], checked: CHECKED_RECENT, form: true, keywords: [['tdac']] },
    { id: 'nzeta', name: 'NZeTA', region: 'New Zealand', code: 'NZ', fee: 'NZ$117', validity: 'Up to 2 years', stay: 'Usually 3 months', status: 'Live', url: 'https://nzeta.immigration.govt.nz/', domain: 'immigration.govt.nz', hosts: ['nzeta.immigration.govt.nz', 'www.immigration.govt.nz', 'immigration.govt.nz'], checked: CHECKED_RECENT, keywords: [['nzeta']] },
    { id: 'canada', name: 'Canada eTA', region: 'Canada', code: 'CA', fee: 'CA$7', validity: 'Up to 5 years', stay: 'Usually 6 months', status: 'Live', url: 'https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/eta/apply.html', domain: 'canada.ca', hosts: ['canada.ca', 'www.canada.ca'], checked: CHECKED_RECENT, keywords: [['canada', 'eta'], ['eta', 'canada'], ['canadaeta']] },
    { id: 'australia', name: 'Australia ETA', region: 'Australia', code: 'AU', fee: 'A$20', validity: 'Up to 1 year', stay: '3 months per visit', status: 'Live', url: 'https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/electronic-travel-authority-601', domain: 'immi.homeaffairs.gov.au', hosts: ['immi.homeaffairs.gov.au'], checked: CHECKED_RECENT, keywords: [['australia', 'eta'], ['eta', 'australia'], ['australiaeta']] },
    { id: 'sgac', name: 'SG Arrival Card', region: 'Singapore', code: 'SG', fee: 'Free', validity: 'Single arrival', stay: 'Per entry permission', status: 'Free', url: 'https://www.ica.gov.sg/enter-transit-depart/entering-singapore/sg-arrival-card', domain: 'ica.gov.sg', hosts: ['ica.gov.sg', 'www.ica.gov.sg'], checked: CHECKED_OLDER, form: true, keywords: [['sgac'], ['singapore', 'arrival']] },
    { id: 'mdac', name: 'MDAC', region: 'Malaysia', code: 'MY', fee: 'Free', validity: 'Single arrival', stay: 'Per entry permission', status: 'Free', url: 'https://imigresen-online.imi.gov.my/mdac/main', domain: 'imigresen-online.imi.gov.my', hosts: ['imigresen-online.imi.gov.my'], checked: CHECKED_OLDER, form: true, keywords: [['mdac']] },
    { id: 'nztd', name: 'NZ Traveller Declaration', region: 'New Zealand', code: 'NZ', fee: 'Free', validity: 'Single arrival', stay: 'Per entry permission', status: 'Free', url: 'https://www.travellerdeclaration.govt.nz/', domain: 'travellerdeclaration.govt.nz', hosts: ['travellerdeclaration.govt.nz', 'www.travellerdeclaration.govt.nz'], checked: CHECKED_OLDER, form: true, keywords: [['nztd'], ['traveller', 'declaration'], ['traveler', 'declaration']] },
    { id: 'vjw', name: 'Visit Japan Web', region: 'Japan', code: 'JP', fee: 'Free', validity: 'Single arrival', stay: 'Per entry permission', status: 'Free', url: 'https://www.vjw.digital.go.jp/', domain: 'vjw.digital.go.jp', hosts: ['vjw.digital.go.jp', 'www.vjw.digital.go.jp'], checked: CHECKED_OLDER, form: true, keywords: [['vjw'], ['visit', 'japan']] },
    { id: 'etravel', name: 'eTravel', region: 'Philippines', code: 'PH', fee: 'Free', validity: 'Single trip', stay: 'Per entry permission', status: 'Free', url: 'https://etravel.gov.ph/', domain: 'etravel.gov.ph', hosts: ['etravel.gov.ph', 'www.etravel.gov.ph'], checked: CHECKED_OLDER, form: true, keywords: [['etravel']] },
    { id: 'k-arrival', name: 'Korea e-Arrival Card', region: 'South Korea', code: 'KR', fee: 'Free', validity: 'Single arrival', stay: 'Per entry permission', status: 'Free', url: 'https://www.e-arrivalcard.go.kr/', domain: 'e-arrivalcard.go.kr', hosts: ['e-arrivalcard.go.kr', 'www.e-arrivalcard.go.kr'], checked: CHECKED_OLDER, form: true, keywords: [['e', 'arrivalcard'], ['korea', 'arrival']] },
    { id: 'arrivecan', name: 'ArriveCAN Declaration', region: 'Canada', code: 'CA', fee: 'Free', validity: 'Single arrival', stay: 'Per entry permission', status: 'Free', url: 'https://www.cbsa-asfc.gc.ca/services/arrivecan/menu-eng.html', domain: 'cbsa-asfc.gc.ca', hosts: ['cbsa-asfc.gc.ca', 'www.cbsa-asfc.gc.ca'], checked: CHECKED_OLDER, form: true, keywords: [['arrivecan']] }
  ];

  /* Extra exact official hosts checked the same way (not part of the 16-system board). */
  var EXTRA_OFFICIAL = [
    { id: 'israel-eta', name: 'Israel ETA-IL', url: 'https://israel-entry.piba.gov.il/', domain: 'israel-entry.piba.gov.il', hosts: ['israel-entry.piba.gov.il'], keywords: [['israel', 'eta'], ['eta', 'il']] },
    { id: 'india-evisa', name: 'India e-Visa', url: 'https://indianvisaonline.gov.in/', domain: 'indianvisaonline.gov.in', hosts: ['indianvisaonline.gov.in', 'www.indianvisaonline.gov.in'], keywords: [['indian', 'visa'], ['india', 'evisa']] },
    { id: 'indonesia-arrival', name: 'All Indonesia Arrival Card', url: 'https://allindonesia.imigrasi.go.id/', domain: 'allindonesia.imigrasi.go.id', hosts: ['allindonesia.imigrasi.go.id'], keywords: [['all', 'indonesia'], ['allindonesia']] },
    { id: 'vietnam-prearrival', name: 'Vietnam Pre-Arrival', url: 'https://prearrival.immigration.gov.vn/', domain: 'prearrival.immigration.gov.vn', hosts: ['prearrival.immigration.gov.vn'], keywords: [['vietnam', 'prearrival'], ['prearrival']] },
    { id: 'laos-immigration', name: 'Laos Immigration', url: 'https://immigration.gov.la/', domain: 'immigration.gov.la', hosts: ['immigration.gov.la', 'www.immigration.gov.la'], keywords: [['laos', 'immigration']] }
  ];

  var ALL = SYSTEMS.concat(EXTRA_OFFICIAL);
  var MONEY_INFO = {
    'etias': ['\u20AC', 20], 'nzeta': ['NZ$', 117], 'uk-eta': ['\u00A3', 20],
    'esta': ['$', 40.62], 'canada': ['CA$', 7], 'k-eta': ['\u20A9', 10000],
    'australia': ['A$', 20], 'tdac': ['', 0]
  };

  function getSystem(id) {
    for (var i = 0; i < ALL.length; i++) if (ALL[i].id === id) return ALL[i];
    return null;
  }
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function money(prefix, value) {
    return prefix + new Intl.NumberFormat('en-US', {
      maximumFractionDigits: 2,
      minimumFractionDigits: Number.isInteger(value) ? 0 : 2
    }).format(value);
  }
  function stripWww(host) { return host.replace(/^www\./, ''); }

  function hostTokens(host) {
    return host.toLowerCase().split(/[.\-_]+/).filter(Boolean);
  }
  function keywordMatch(system, host) {
    var tokens = hostTokens(host);
    var joined = tokens.join('');
    return (system.keywords || []).some(function (kw) {
      if (kw.length === 1) return tokens.indexOf(kw[0]) !== -1 || joined === kw[0];
      for (var i = 0; i + kw.length <= tokens.length; i++) {
        var ok = true;
        for (var j = 0; j < kw.length; j++) if (tokens[i + j] !== kw[j]) { ok = false; break; }
        if (ok) return true;
      }
      return joined.indexOf(kw.join('')) !== -1 && tokens.some(function (t) { return t.indexOf(kw.join('')) !== -1; });
    });
  }
  /* Official domain used as a lookalike prefix: gov.uk.evil.example, x.gov.uk.evil.com */
  function domainPrefixMatch(system, host) {
    var domains = [system.domain].concat(system.hosts || []);
    for (var i = 0; i < domains.length; i++) {
      var d = stripWww(domains[i]);
      if (host !== d && host !== 'www.' + d &&
          (host.indexOf(d + '.') === 0 || host.indexOf('.' + d + '.') !== -1)) return true;
    }
    return false;
  }
  function underOfficialDomain(host) {
    return ALL.some(function (s) {
      return (s.hosts || []).some(function (h) {
        var d = stripWww(h);
        return host.length > d.length && host.slice(-(d.length + 1)) === '.' + d;
      });
    });
  }
  function findRelated(host, userinfo) {
    var i, s;
    for (i = 0; i < ALL.length; i++) { s = ALL[i]; if (domainPrefixMatch(s, host)) return s; }
    if (userinfo) {
      var ui = decodeURIComponent(userinfo).toLowerCase();
      for (i = 0; i < ALL.length; i++) {
        s = ALL[i];
        if (ui.indexOf(s.domain) !== -1 || (s.hosts || []).some(function (h) { return ui.indexOf(h) !== -1; })) return s;
      }
      for (i = 0; i < ALL.length; i++) { s = ALL[i]; if (keywordMatch(s, ui)) return s; }
    }
    for (i = 0; i < ALL.length; i++) { s = ALL[i]; if (keywordMatch(s, host)) return s; }
    return null;
  }

  function checkAddress(raw) {
    var value = String(raw == null ? '' : raw).trim();
    if (!value || /\s/.test(value)) return null;
    var candidate = value.replace(/^\/\//, '');
    if (!/^[a-z][a-z0-9+.-]*:\/\//i.test(candidate)) candidate = 'https://' + candidate;
    var u;
    try { u = new URL(candidate); } catch (e) { return null; }
    if (u.protocol !== 'http:' && u.protocol !== 'https:') return null;
    var host = u.hostname.toLowerCase();
    if (!host || host.indexOf('.') === -1 || host.slice(-1) === '.' || host.indexOf('..') !== -1) return null;
    if (!/^[a-z0-9.-]+$/.test(host)) return null;

    var at = !!(u.username || u.password);
    var exact = ALL.filter(function (s) { return (s.hosts || []).indexOf(host) !== -1; });
    var direct = null;
    if (exact.length) {
      direct = exact.filter(function (s) {
        try {
          var p = new URL(s.url).pathname;
          return p !== '/' && u.pathname.indexOf(p) === 0;
        } catch (e) { return false; }
      })[0] || exact[0];
    }
    var related = direct || findRelated(host, u.username);
    var type;
    if (direct && !at && !u.port && u.protocol === 'https:') {
      type = 'official';
    } else if (at || host.slice(-8) === '.example' ||
               (!direct && related && !underOfficialDomain(host))) {
      type = 'fake';
    } else {
      type = 'unknown';
    }
    return { type: type, host: host, system: related || undefined, at: at };
  }

  /* ---------- Verdict rendering (prototype Verdict markup) ---------- */
  var ICON_EXTERNAL = '<svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M8 16 19 5m-8 0h8v8"/><path d="M18 14v5H5V6h5"/></svg>';
  var ICON_ARROW = '<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15m-6-6 6 6-6 6"/></svg>';
  var ICON_CHECK = '<svg aria-hidden="true" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12 4 4L19 6"/></svg>';
  var ICON_X = '<svg aria-hidden="true" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="m7 7 10 10M17 7 7 17"/></svg>';
  var ICON_INFO = '<svg aria-hidden="true" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5m0-8h.01"/></svg>';
  var ICON_CLOCK = '<svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>';

  function feeLine(s) {
    if (!s) return '';
    if (s.id === 'etias') return ETIAS_LINE;
    if (s.fee && s.status) return s.name + ' \u00B7 ' + s.fee + ' \u00B7 ' + s.status;
    return s.name;
  }
  function renderVerdict(el, result) {
    if (!el || !result) return;
    var s = result.system;
    var official = result.type === 'official';
    var tone = official ? 'green' : result.type === 'fake' ? 'coral' : 'amber';
    var label = official ? 'Official' : result.type === 'fake' ? 'Not official' : 'Unknown';
    var html = '<div class="v-top"><span class="pill pill-' + tone + '">' + (official ? ICON_CHECK : result.type === 'fake' ? ICON_X : ICON_INFO) + label + '</span>';
    if (s && s.checked) html += '<span class="checked">' + ICON_CLOCK + 'Checked: ' + esc(s.checked) + '</span>';
    html += '</div><p class="v-host">' + esc(result.host) + '</p>';
    if (s && official) html += '<p class="v-line">' + esc(feeLine(s)) + '</p>';
    if (result.type === 'fake') {
      html += '<div class="v-note"><p>' +
        (result.at ? 'Text before @ is not the site.' : 'An @ can hide the real hostname.') +
        '</p><p>A lookalike name is not the official domain.</p></div>';
      if (s) html += '<p class="v-line">' + esc(feeLine(s)) + '</p>';
    }
    if (result.type === 'unknown') {
      html += '<div class="v-note"><ol><li>Find the system on the Status Board.</li>' +
        '<li>Match the full hostname.</li><li>Open the official link directly.</li></ol></div>';
    }
    html += '<div class="v-act">';
    if (s && result.type !== 'unknown') {
      html += '<a class="btn btn-primary" href="' + esc(s.url) + '" target="_blank" rel="noopener noreferrer">Official site' + ICON_EXTERNAL + '</a>';
    } else {
      html += '<a class="btn btn-secondary" href="/board/">Status Board' + ICON_ARROW + '</a>';
    }
    html += '</div>';
    el.className = 'verdict ' + result.type;
    el.setAttribute('aria-live', 'polite');
    el.innerHTML = html;
    el.hidden = false;
  }

  /* ---------- Helpers ---------- */
  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function setTextKeepIcon(el, text) {
    if (!el) return;
    var svg = el.querySelector ? el.querySelector('svg') : null;
    el.textContent = text;
    if (svg) el.appendChild(svg);
  }
  function setPill(el, system) {
    if (!el || !system) return;
    el.className = 'pill ' + (system.status === 'Not live' ? 'pill-amber' : 'pill-green');
    el.innerHTML = (system.status === 'Not live' ? ICON_CLOCK.replace('14','12').replace('14','12') : ICON_CHECK) + esc(system.status || '');
  }
  function setOfficialLink(el, system) {
    if (!el || !system) return;
    el.href = system.url;
    el.target = '_blank';
    el.rel = 'noopener noreferrer';
    setTextKeepIcon(el, system.domain);
  }

  /* ---------- Nav ---------- */
  function initNav() {
    var groups = $$('.nav-group');
    function closeGroup(g) {
      g.classList.remove('open');
      var btn = $('.nav-btn', g);
      if (btn) btn.setAttribute('aria-expanded', 'false');
    }
    function openGroup(g) {
      groups.forEach(function (other) { if (other !== g) closeGroup(other); });
      g.classList.add('open');
      var btn = $('.nav-btn', g);
      if (btn) btn.setAttribute('aria-expanded', 'true');
    }
    groups.forEach(function (g) {
      var btn = $('.nav-btn', g);
      g.addEventListener('mouseenter', function () { openGroup(g); });
      g.addEventListener('mouseleave', function () { closeGroup(g); });
      g.addEventListener('focusin', function () { openGroup(g); });
      g.addEventListener('focusout', function (e) {
        if (!g.contains(e.relatedTarget)) closeGroup(g);
      });
      if (btn) btn.addEventListener('click', function () {
        if (g.classList.contains('open')) closeGroup(g); else openGroup(g);
      });
    });
    document.addEventListener('click', function (e) {
      if (!e.target.closest || !e.target.closest('.nav-group')) groups.forEach(closeGroup);
    });

    var menuBtn = $('.menu-btn');
    var mobileNav = $('.mobile-nav');
    function closeMobile(refocus) {
      if (!mobileNav) return;
      mobileNav.classList.remove('open');
      if (menuBtn) {
        menuBtn.setAttribute('aria-expanded', 'false');
        if (refocus) menuBtn.focus();
      }
    }
    if (menuBtn && mobileNav) {
      menuBtn.addEventListener('click', function () {
        var open = mobileNav.classList.toggle('open');
        menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
        groups.forEach(closeGroup);
      });
    }
    $$('.m-group').forEach(function (g) {
      var btn = $('.m-btn', g);
      if (!btn) return;
      btn.addEventListener('click', function () {
        var wasOpen = g.classList.contains('open');
        $$('.m-group.open').forEach(function (other) {
          other.classList.remove('open');
          var b = $('.m-btn', other);
          if (b) b.setAttribute('aria-expanded', 'false');
        });
        if (!wasOpen) {
          g.classList.add('open');
          btn.setAttribute('aria-expanded', 'true');
        }
      });
    });
    document.addEventListener('keydown', function (e) {
      if (e.key !== 'Escape') return;
      var open = $('.nav-group.open');
      if (open) {
        closeGroup(open);
        var btn = $('.nav-btn', open);
        if (btn) btn.focus();
      } else if (mobileNav && mobileNav.classList.contains('open')) {
        closeMobile(true);
      }
    });
  }

  /* ---------- Checker forms + try chips ---------- */
  function formErrorEl(form) {
    var el = $('.form-error', form) ||
      (form.parentElement && $('.form-error', form.parentElement));
    if (!el) {
      el = document.createElement('p');
      el.className = 'form-error';
      el.setAttribute('role', 'alert');
      form.parentNode.insertBefore(el, form.nextSibling);
    }
    return el;
  }
  function submitCheck(form) {
    var input = $('input', form);
    if (!input) return;
    var raw = input.value;
    var result = checkAddress(raw);
    var error = formErrorEl(form);
    if (!result) {
      error.textContent = 'Enter a valid web address.';
      error.hidden = false;
      input.setAttribute('aria-invalid', 'true');
      input.focus();
      return;
    }
    error.hidden = true;
    input.removeAttribute('aria-invalid');
    if (form.id === 'home-check') {
      window.location.href = '/checker/?q=' + encodeURIComponent(raw.trim());
      return;
    }
    var targetSel = form.getAttribute('data-target');
    var target = (targetSel && $(targetSel)) || $('#verdict');
    renderVerdict(target, result);
    var ad = $('#checker-ad');
    if (ad) { ad.hidden = false; ad.classList.add('revealed'); }
  }
  function initChecker() {
    $$('.check-form').forEach(function (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        submitCheck(form);
      });
      var input = $('input', form);
      if (input) input.addEventListener('input', function () {
        input.removeAttribute('aria-invalid');
        var error = $('.form-error', form) ||
          (form.parentElement && $('.form-error', form.parentElement));
        if (error) error.hidden = true;
      });
    });
    $$('[data-sample]').forEach(function (chip) {
      chip.addEventListener('click', function () {
        var form = chip.closest ? chip.closest('.check-form') : null;
        if (!form) {
          var wrap = chip.closest ? chip.closest('.hero-check, .panel, section, div') : null;
          form = (wrap && $('.check-form', wrap)) || $('.check-form');
        }
        if (!form) return;
        var input = $('input', form);
        if (input) input.value = chip.getAttribute('data-sample') || '';
        submitCheck(form);
      });
    });
    /* Checker page: ?q= from the home form */
    var params = new URLSearchParams(window.location.search);
    var q = params.get('q');
    if (q) {
      var form = $$('.check-form').filter(function (f) { return f.id !== 'home-check'; })[0];
      if (form) {
        var input = $('input', form);
        if (input) input.value = q;
        submitCheck(form);
      }
    }
  }

  /* ---------- Calculator ---------- */
  function initCalculator() {
    var chipsWrap = $('#calc-chips');
    if (!chipsWrap) return;
    var chips = $$('[data-id]', chipsWrap);
    var countEl = $('#calc-count'), minus = $('#calc-minus'), plus = $('#calc-plus');
    var nzOptions = $('#calc-nz-options');
    var exemptEl = $('#calc-ivl-exempt');
    var totalEl = $('#calc-total'), subEl = $('#calc-total-sub'), perEl = $('#calc-per-person');
    var pillEl = $('#calc-pill'), checkedEl = $('#calc-checked'), officialEl = $('#calc-official');
    var etiasNote = $('#calc-etias-note');
    var webChips = nzOptions ? $$('[data-web]', nzOptions) : [];

    var activeChip = chips.filter(function (c) { return c.getAttribute('aria-pressed') === 'true'; })[0];
    var state = {
      id: (activeChip && activeChip.getAttribute('data-id')) || 'nzeta',
      count: Math.min(10, Math.max(1, parseInt(countEl && countEl.textContent, 10) || 1)),
      web: false,
      exempt: !!(exemptEl && exemptEl.checked)
    };
    var activeWeb = webChips.filter(function (c) { return c.getAttribute('aria-pressed') === 'true'; })[0];
    if (activeWeb) state.web = isWebChip(activeWeb);
    function isWebChip(chip) {
      var v = (chip.getAttribute('data-web') || '').toLowerCase();
      if (v === 'true' || v === 'web' || v === '1') return true;
      if (v === 'false' || v === 'app' || v === '0') return false;
      return /web/i.test(chip.textContent);
    }
    function fmt(prefix, value, id) {
      if (id === 'tdac' && value === 0) return 'Free';
      return money(prefix, value);
    }
    function render() {
      var s = getSystem(state.id) || SYSTEMS[0];
      var info = MONEY_INFO[state.id] || ['', 0];
      var prefix = info[0], rate = info[1];
      var nz = state.id === 'nzeta';
      var base = nz ? (state.web ? 23 : 17) : rate;
      var levy = nz && !state.exempt ? 100 : 0;
      var due = state.id === 'etias' ? 0 : base + levy;

      chips.forEach(function (c) {
        var on = c.getAttribute('data-id') === state.id;
        c.setAttribute('aria-pressed', on ? 'true' : 'false');
        c.classList.toggle('active', on);
      });
      webChips.forEach(function (c) {
        var on = isWebChip(c) === state.web;
        c.setAttribute('aria-pressed', on ? 'true' : 'false');
        c.classList.toggle('active', on);
      });
      if (nzOptions) nzOptions.hidden = !nz;
      if (countEl) countEl.textContent = String(state.count);
      if (minus) minus.disabled = state.count <= 1;
      if (plus) plus.disabled = state.count >= 10;
      if (totalEl) totalEl.textContent = fmt(prefix, due * state.count, state.id);
      if (subEl) subEl.textContent = 'Family total \u00B7 ' + state.count + (state.count === 1 ? ' traveler' : ' travelers');
      if (perEl) {
        var rows = [['Application', fmt(prefix, base, state.id)]];
        if (nz) rows.push(['IVL', money(prefix, levy)]);
        rows.push(['Payable today', fmt(prefix, due, state.id)]);
        perEl.innerHTML = rows.map(function (r) {
          return '<div><dt>' + esc(r[0]) + '</dt><dd>' + esc(r[1]) + '</dd></div>';
        }).join('');
      }
      setPill(pillEl, s);
      if (checkedEl) checkedEl.textContent = 'Checked: ' + s.checked;
      setOfficialLink(officialEl, s);
      if (etiasNote) {
        etiasNote.hidden = state.id !== 'etias';
        if (state.id === 'etias') etiasNote.textContent = ETIAS_LINE;
      }
    }
    chips.forEach(function (c) {
      c.addEventListener('click', function () { state.id = c.getAttribute('data-id'); render(); });
    });
    webChips.forEach(function (c) {
      c.addEventListener('click', function () { state.web = isWebChip(c); render(); });
    });
    if (minus) minus.addEventListener('click', function () { state.count = Math.max(1, state.count - 1); render(); });
    if (plus) plus.addEventListener('click', function () { state.count = Math.min(10, state.count + 1); render(); });
    if (exemptEl) exemptEl.addEventListener('change', function () { state.exempt = exemptEl.checked; render(); });
    render();
  }

  /* ---------- Middleman ---------- */
  function initMiddleman() {
    var scheme = $('#mid-scheme'), amount = $('#mid-amount');
    if (!scheme || !amount) return;
    var verdict = $('#mid-verdict'), above = $('#mid-above');
    var pillEl = $('#mid-pill'), checkedEl = $('#mid-checked'), officialEl = $('#mid-official');
    function render() {
      var s = getSystem(scheme.value) || getSystem('nzeta');
      var info = MONEY_INFO[s.id] || ['', 0];
      var prefix = info[0];
      var due = s.id === 'etias' ? 0 : info[1];
      var dueText = (s.id === 'tdac' && due === 0) ? 'Free' : money(prefix, due);
      var raw = amount.value.trim();
      var value = Number(raw);
      var valid = raw !== '' && Number.isFinite(value) && value >= 0;
      if (verdict) {
        verdict.textContent = valid
          ? 'You paid ' + money(prefix, value) + '. Official total ' + dueText + '.'
          : 'Official total ' + dueText + '.';
      }
      if (above) {
        if (valid && value > due) {
          above.textContent = money(prefix, value - due) + ' above the official total';
          above.hidden = false;
        } else if (!valid) {
          above.textContent = 'Enter a nonnegative amount.';
          above.hidden = false;
        } else {
          above.textContent = '';
          above.hidden = true;
        }
      }
      amount.setAttribute('aria-invalid', raw !== '' && !valid ? 'true' : 'false');
      setPill(pillEl, s);
      if (checkedEl) checkedEl.textContent = 'Checked: ' + s.checked;
      setOfficialLink(officialEl, s);
    }
    scheme.addEventListener('change', render);
    amount.addEventListener('input', render);
    render();
  }

  /* ---------- Board + posts filtering ---------- */
  function initFilter(opts) {
    var search = $(opts.search);
    var filtersWrap = $(opts.filters);
    var empty = $(opts.empty);
    var items = $$(opts.items);
    if (!items.length && !search && !filtersWrap) return;
    var chips = filtersWrap ? $$('.chip[data-filter]', filtersWrap) : [];
    var active = 'All';
    var activeChip = chips.filter(function (c) { return c.getAttribute('aria-pressed') === 'true'; })[0];
    if (activeChip) active = activeChip.getAttribute('data-filter') || 'All';
    function apply() {
      var q = search ? search.value.trim().toLowerCase() : '';
      var visible = 0;
      items.forEach(function (item) {
        var cat = item.getAttribute(opts.attr) || '';
        var hay = ((item.getAttribute('data-search') || '') + ' ' + item.textContent).toLowerCase();
        var show = (active.toLowerCase() === 'all' || cat.toLowerCase() === active.toLowerCase()) &&
          (!q || hay.indexOf(q) !== -1);
        item.hidden = !show;
        if (show) visible++;
      });
      if (empty) empty.hidden = visible !== 0;
    }
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        active = chip.getAttribute('data-filter') || 'All';
        chips.forEach(function (c) {
          var on = c === chip;
          c.setAttribute('aria-pressed', on ? 'true' : 'false');
          c.classList.toggle('active', on);
        });
        apply();
      });
    });
    if (search) search.addEventListener('input', apply);
    apply();
  }

  /* ---------- Home search ---------- */
  function initHomeSearch() {
    var input = $('#wire-search'), results = $('#search-results');
    if (!input || !results) return;
    var indexPromise = null;
    function loadIndex() {
      if (!indexPromise) {
        indexPromise = fetch('/search-index.json')
          .then(function (r) { return r.ok ? r.json() : []; })
          .then(function (data) { return Array.isArray(data) ? data : []; })
          .catch(function () { return []; });
      }
      return indexPromise;
    }
    input.addEventListener('focus', loadIndex);
    input.addEventListener('input', function () {
      var q = input.value.trim().toLowerCase();
      if (q.length < 2) { results.innerHTML = ''; return; }
      loadIndex().then(function (index) {
        if (input.value.trim().toLowerCase() !== q) return;
        var hits = index.filter(function (entry) {
          return ((entry.title || '') + ' ' + (entry.desc || '')).toLowerCase().indexOf(q) !== -1;
        }).slice(0, 6);
        results.innerHTML = hits.map(function (entry) {
          var url = String(entry.url || '#');
          if (!/^(\/|https:\/\/)/.test(url)) url = '#';
          return '<a href="' + esc(url) + '"><strong>' + esc(entry.title || '') + '</strong>' +
            (entry.desc ? '<span>' + esc(entry.desc) + '</span>' : '') + '</a>';
        }).join('');
      });
    });
  }

  /* ---------- Scam signs ---------- */
  function initScamSigns() {
    var boxes = $$('.sign-check');
    var count = $('#sign-count');
    if (!boxes.length || !count) return;
    function update() {
      var n = boxes.filter(function (b) { return b.checked; }).length;
      if (/^(SPAN|OUTPUT|STRONG|B)$/.test(count.tagName)) {
        count.textContent = String(n);
      } else {
        count.textContent = n + ' warning ' + (n === 1 ? 'sign' : 'signs') + ' marked';
      }
    }
    boxes.forEach(function (b) { b.addEventListener('change', update); });
    update();
  }

  function init() {
    initNav();
    initChecker();
    initCalculator();
    initMiddleman();
    initFilter({ search: '#board-search', filters: '#board-filters', items: 'tr[data-status][data-search]', attr: 'data-status', empty: '#board-empty' });
    initFilter({ search: '#posts-search', filters: '#posts-filters', items: '[data-category][data-search]', attr: 'data-category', empty: '#posts-empty' });
    initHomeSearch();
    initScamSigns();
  }

  window.Wire = { SYSTEMS: SYSTEMS, checkAddress: checkAddress, moneyInfo: MONEY_INFO };
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
