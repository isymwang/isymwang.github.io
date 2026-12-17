(function () {
  'use strict';
  function setLanguage(language, save) {
    language = language === 'zh' ? 'zh' : 'en';
    document.documentElement.dataset.language = language;
    document.documentElement.lang = language === 'zh' ? 'zh-CN' : 'en';
    document.querySelectorAll('[data-set-language]').forEach(function (button) {
      button.setAttribute('aria-pressed', String(button.dataset.setLanguage === language));
    });
    document.querySelectorAll('[data-en-label]').forEach(function (element) {
      element.setAttribute('aria-label', element.getAttribute('data-' + language + '-label'));
    });
    if (save) {
      try { localStorage.setItem('homepage-language', language); } catch (error) {}
      try {
        var url = new URL(location.href);
        url.searchParams.set('lang', language);
        history.replaceState(null, '', url.href);
      } catch (error) {}
    }
    document.dispatchEvent(new CustomEvent('languagechange', { detail: { language: language } }));
  }
  document.querySelectorAll('[data-set-language]').forEach(function (button) {
    button.addEventListener('click', function () { setLanguage(button.dataset.setLanguage, true); });
  });
  setLanguage(document.documentElement.dataset.language, false);
  document.querySelectorAll('a[href]').forEach(function (link) {
    if (/^https?:/.test(link.href) && new URL(link.href).origin !== location.origin) {
      link.target = '_blank';
      link.rel = 'noopener noreferrer';
    }
  });
})();

(function () {
  'use strict';

  function bibtex(actions) {
    var paper = actions.closest('article');
    var meta = actions.dataset;
    var title = paper.querySelector('.paper-title').textContent.trim();
    var authors = paper.querySelector('.paper-authors').textContent
      .replace(/[*#]/g, '').split(',').map(function (name) {
        return name.trim().replace(/^and\s+/i, '');
      });
    var venue = paper.querySelector('.paper-venue').textContent.trim()
      .replace(/(?: \([^()]*\d{4}\)|, \d{4})$/, '');
    var fields = {
      author: authors.join(' and '),
      title: title.replace(/\b[A-Z]{2,}(?:-[A-Z]{2,})*\b/g, '{$&}')
    };
    fields[meta.type === 'inproceedings' ? 'booktitle' : 'journal'] = venue;
    ['year', 'volume', 'number', 'pages', 'doi'].forEach(function (name) {
      if (meta[name]) fields[name] = meta[name];
    });
    var lines = Object.keys(fields).map(function (name) {
      return '  ' + name + ' = {' + fields[name].replace(/[&%_$#]/g, '\\$&') + '}';
    });
    return '@' + meta.type + '{' + meta.key + ',\n' + lines.join(',\n') + '\n}\n';
  }

  document.querySelectorAll('.paper-links[data-key]').forEach(function (actions) {
    var toggle = actions.querySelector('.bib-toggle');
    var panel = actions.querySelector('.bib-panel');
    var entry = actions.querySelector('.bib-entry');
    var status = actions.querySelector('.bib-status');
    var manual = actions.querySelector('.bib-manual');
    var timer;

    toggle.addEventListener('click', function () {
      if (!entry.textContent) entry.textContent = bibtex(actions);
      panel.hidden = !panel.hidden;
      toggle.setAttribute('aria-expanded', String(!panel.hidden));
      status.hidden = manual.hidden = true;
    });

    actions.querySelector('.bib-copy').addEventListener('click', async function () {
      clearTimeout(timer);
      status.hidden = manual.hidden = true;
      try {
        await navigator.clipboard.writeText(entry.textContent);
        status.hidden = false;
        timer = setTimeout(function () { status.hidden = true; }, 2000);
      } catch (error) {
        var range = document.createRange();
        range.selectNodeContents(entry);
        var selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
        manual.hidden = false;
      }
    });
  });
})();

(function () {
  'use strict';
  var visitors = document.getElementById('homepage-visitors');
  var views = document.getElementById('homepage-views');
  if (!visitors || !views || location.origin !== 'https://isymwang.github.io') return;

  // Both languages and all section links share one homepage counter.
  var endpoint = 'https://bsz.iirose.cn/api';
  var identityKey = 'homepage-bsz-id';
  var firstVisit = true;
  var pending = false;
  var refreshTimer;

  function formatCount(count) {
    return Number.isSafeInteger(count) && count >= 0 ? count.toLocaleString('en-US') : '—';
  }

  function displayStats(uv, pv) {
    var label = formatCount(uv);
    var digits = label === '—' ? '–––––' : String(uv).padStart(5, '0');
    if (visitors.textContent !== digits) {
      visitors.setAttribute('aria-label', label);
      visitors.replaceChildren(...Array.from(digits, function (digit) {
        var cell = document.createElement('span');
        cell.textContent = digit;
        return cell;
      }));
    }
    var text = formatCount(pv);
    if (views.textContent !== text) views.textContent = text;
  }

  async function updateStats() {
    clearTimeout(refreshTimer);
    if (document.hidden || pending) return;
    pending = true;
    // POST counts a page load. All subsequent requests, including retries, are read-only.
    var method = firstVisit ? 'POST' : 'GET';
    firstVisit = false;
    var headers = { 'x-bsz-referer': location.origin + '/' };
    if (method === 'POST') {
      try {
        var identity = localStorage.getItem(identityKey);
        if (identity) headers.Authorization = 'Bearer ' + identity;
      } catch (error) { /* Storage may be disabled in private browsing. */ }
    }

    var controller = new AbortController();
    var timeout = setTimeout(function () { controller.abort(); }, 8000);
    try {
      var response = await fetch(endpoint, {
        method: method, headers: headers, signal: controller.signal,
        cache: 'no-store', credentials: 'omit', referrerPolicy: 'origin'
      });
      if (!response.ok) throw new Error('Visitor statistics unavailable');
      var result = await response.json();
      if (!result.success || !result.data) throw new Error('Invalid visitor statistics');
      var newIdentity = response.headers.get('Set-Bsz-Identity');
      if (method === 'POST' && newIdentity) {
        try { localStorage.setItem(identityKey, newIdentity); } catch (error) {}
      }
      displayStats(result.data.page_uv, result.data.page_pv);
    } catch (error) {
      displayStats(null, null);
    } finally {
      clearTimeout(timeout);
      pending = false;
      if (!document.hidden) refreshTimer = setTimeout(updateStats, 60000);
    }
  }

  document.addEventListener('visibilitychange', updateStats);
  updateStats();
})();
