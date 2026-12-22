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
  var stats = document.querySelector('.visit-stats');
  var visitors = document.getElementById('homepage-visitors');
  var views = document.getElementById('homepage-views');
  if (!stats || !visitors || !views) return;

  var online = location.origin === 'https://isymwang.github.io';
  var endpoints = ['https://bsz.iirose.cn/api', 'https://busuanzi.9420.ltd/api'];
  var identityKey = 'homepage-bsz-id';
  var cacheKey = 'homepage-visit-counts';
  var status = stats.querySelector('.visit-status');
  var stamp = status && status.querySelector('time');
  var needsVisit = true;
  var pending = false;
  var refreshTimer;

  function counts(uv, pv, updated) {
    if (!/^[0-9]+$/.test(uv) || !/^[0-9]+$/.test(pv) ||
        !Number.isSafeInteger(Number(uv)) || !Number.isSafeInteger(Number(pv)) ||
        !Number.isFinite(Date.parse(updated))) return null;
    return { uv: Number(uv), pv: Number(pv), updated: updated };
  }

  var last = counts(stats.dataset.uv, stats.dataset.pv, stats.dataset.updated);
  if (online) {
    try {
      var previous = JSON.parse(localStorage.getItem(cacheKey));
      var saved = previous && counts(previous.uv, previous.pv, previous.updated);
      if (saved && (!last || saved.updated > last.updated)) last = saved;
    } catch (error) { /* Storage may be unavailable in private browsing. */ }
  }

  function display(data, stale) {
    if (!data) return;
    var digits = String(data.uv).padStart(5, '0');
    if (visitors.textContent !== digits) {
      visitors.setAttribute('aria-label', data.uv.toLocaleString('en-US'));
      visitors.textContent = '';
      for (var digit of digits) {
        var cell = document.createElement('span');
        cell.textContent = digit;
        visitors.appendChild(cell);
      }
    }
    var text = data.pv.toLocaleString('en-US');
    if (views.textContent !== text) views.textContent = text;
    if (status) status.hidden = !stale;
    if (stale && stamp) {
      stamp.dateTime = data.updated;
      stamp.textContent = new Date(data.updated).toLocaleString('sv-SE', {
        year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit'
      });
    }
  }

  async function request(url, method) {
    var headers = { 'x-bsz-referer': location.origin + '/' };
    if (method === 'POST') {
      try {
        var identity = localStorage.getItem(identityKey);
        if (identity) headers.Authorization = 'Bearer ' + identity;
      } catch (error) {}
    }
    var controller = new AbortController();
    var timeout = setTimeout(function () { controller.abort(); }, method === 'GET' ? 4000 : 8000);
    try {
      var response = await fetch(url, {
        method: method, headers: headers, signal: controller.signal,
        cache: 'no-store', credentials: 'omit', referrerPolicy: 'origin'
      });
      if (!response.ok) throw new Error('Visitor statistics unavailable');
      var result = await response.json();
      var data = result.success && result.data;
      var current = data && counts(data.page_uv, data.page_pv, new Date().toISOString());
      if (!current) throw new Error('Invalid visitor statistics');
      var newIdentity = response.headers.get('Set-Bsz-Identity');
      if (method === 'POST' && newIdentity) {
        try { localStorage.setItem(identityKey, newIdentity); } catch (error) {}
      }
      return current;
    } finally {
      clearTimeout(timeout);
    }
  }

  async function updateStats() {
    clearTimeout(refreshTimer);
    if (document.hidden || pending) return;
    pending = true;
    var delay = 60000;
    try {
      // Only retry reads. A lost POST response can still mean the visit was counted.
      var endpoint = endpoints[0];
      try {
        last = await request(endpoint, 'GET');
      } catch (error) {
        endpoint = endpoints[1];
        last = await request(endpoint, 'GET');
      }
      display(last, false);
      if (needsVisit && !document.hidden) {
        needsVisit = false;
        last = await request(endpoint, 'POST');
        display(last, false);
      }
    } catch (error) {
      display(last, true);
      delay = 15000;
    } finally {
      if (last) {
        try { localStorage.setItem(cacheKey, JSON.stringify(last)); } catch (error) {}
      }
      pending = false;
      if (!document.hidden) refreshTimer = setTimeout(updateStats, delay);
    }
  }

  display(last, true);
  if (!online) return;
  document.addEventListener('visibilitychange', updateStats);
  window.addEventListener('online', updateStats);
  updateStats();
})();
