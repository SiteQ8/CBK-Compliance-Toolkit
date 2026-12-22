// Keeps only the sub domains in one state. A domain with nothing left in it goes too.
(function () {
  var buttons = Array.prototype.slice.call(document.querySelectorAll('#filter button'));
  var groups = Array.prototype.slice.call(document.querySelectorAll('.list tbody'));

  function show(state) {
    buttons.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.show === state)); });
    groups.forEach(function (group) {
      var left = 0;
      group.querySelectorAll('tr[data-s]').forEach(function (row) {
        row.hidden = state !== '' && row.dataset.s !== state;
        if (!row.hidden) left += 1;
      });
      group.hidden = left === 0;
    });
  }

  buttons.forEach(function (b) { b.addEventListener('click', function () { show(b.dataset.show); }); });
  // a square of the dashboard leads to its sub domain, so nothing may hide it
  document.querySelectorAll('.cells a').forEach(function (a) { a.addEventListener('click', function () { show(''); }); });
})();
