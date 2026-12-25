// Builds a table of contents for posts with three or more headings.
(function () {
  var header = document.querySelector('.post-header');
  if (!header) return;
  var heads = Array.from(header.parentNode.querySelectorAll('h2, h3'));
  if (heads.length < 3) return;

  var toc = document.createElement('details');
  toc.className = 'toc';
  toc.innerHTML = '<summary>Contents</summary><nav aria-label="Table of contents"><ol></ol></nav>';
  var list = toc.querySelector('ol');
  var links = heads.map(function (h, i) {
    if (!h.id) {
      var slug = h.textContent.trim().toLowerCase().replace(/[^\p{L}\p{N}]+/gu, '-').replace(/^-|-$/g, '');
      h.id = slug && !document.getElementById(slug) ? slug : 'section-' + (i + 1);
    }
    var li = document.createElement('li');
    li.className = 'toc-' + h.tagName.toLowerCase();
    var a = document.createElement('a');
    a.href = '#' + h.id;
    a.textContent = h.textContent;
    li.appendChild(a);
    list.appendChild(li);
    return a;
  });
  header.after(toc);
  header.closest('.content').classList.add('has-toc');

  // Always open beside the post on wide screens, collapsed above it on small ones.
  var wide = window.matchMedia('(min-width: 1400px)');
  function sync() { toc.open = wide.matches; }
  wide.addEventListener('change', sync);
  sync();

  function mark() {
    var current = -1;
    heads.forEach(function (h, i) { if (h.getBoundingClientRect().top < 120) current = i; });
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) current = heads.length - 1;
    links.forEach(function (a, i) {
      a.classList.toggle('active', i === current);
      if (i === current) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
    });
  }
  window.addEventListener('scroll', mark, { passive: true });
  mark();

  // Heading ids are added above, so honour a #link the page was opened with.
  if (location.hash) {
    var target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (target) target.scrollIntoView();
  }
})();
