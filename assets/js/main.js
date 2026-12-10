(function () {
  // Mobile menu
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      document.body.style.overflow = open ? 'hidden' : '';
    });
  }

  // Year
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // Click-to-load map (no third-party cookies until the visitor asks)
  document.querySelectorAll('[data-map]').forEach(function (box) {
    box.querySelector('button').addEventListener('click', function () {
      var f = document.createElement('iframe');
      f.className = 'map';
      f.loading = 'lazy';
      f.title = 'getvisa365 ofis konumu';
      f.referrerPolicy = 'no-referrer-when-downgrade';
      f.src = box.getAttribute('data-map');
      box.replaceWith(f);
    });
  });

  // Forms -> e-mail (FormSubmit) with WhatsApp fallback
  var ENDPOINT = 'https://api.web3forms.com/submit';
  var ACCESS_KEY = '3986d8e8-2a29-4340-b4b2-cf36a7689594'; // Web3Forms public form key
  var WA = '905380570623';
  document.querySelectorAll('form[data-lead]').forEach(function (form) {
    var msg = form.querySelector('.form-msg');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.querySelector('.hp input').value) return;
      var data = {};
      new FormData(form).forEach(function (v, k) { if (k !== '_honey') data[k] = v; });
      data.subject = 'Yeni başvuru: ' + (data['Vize türü'] || '') + ' - ' + (data['Ad Soyad'] || '');
      data.access_key = ACCESS_KEY;
      data.from_name = 'getvisa365.com';
      data['Sayfa'] = location.href;
      var submit = form.querySelector('button[type=submit]');
      submit.disabled = true; submit.textContent = 'Gönderiliyor...';
      msg.className = 'form-msg';
      var ctrl = ('AbortController' in window) ? new AbortController() : null;
      var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, 10000);
      fetch(ENDPOINT, {
        method: 'POST',
        signal: ctrl ? ctrl.signal : undefined,
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify(data)
      }).then(function (r) { return r.json().then(function (j) { if (!r.ok || !j.success) throw new Error(j.message || r.status); return j; }); })
        .then(function () {
          msg.className = 'form-msg ok';
          msg.textContent = 'Teşekkürler! Talebiniz bize ulaştı. Uzman danışmanımız en kısa sürede sizinle iletişime geçecek.';
          form.reset();
        })
        .catch(function () {
          var text = 'Merhaba, vize danışmanlığı almak istiyorum.%0A' +
            Object.keys(data).filter(function (k) { return k[0] !== '_' && ['Sayfa','KVKK onayı','access_key','from_name','subject'].indexOf(k) < 0; })
              .map(function (k) { return k + ': ' + encodeURIComponent(data[k]); }).join('%0A');
          msg.className = 'form-msg err';
          msg.innerHTML = 'Form şu anda e-posta ile iletilemedi. Bilgileriniz hazır: <a class="btn btn-wa" style="margin:10px 0 4px;width:100%" href="https://wa.me/' + WA + '?text=' + text + '" target="_blank" rel="noopener">Talebimi WhatsApp ile gönder</a>ya da 0538 057 06 23 numarasını arayın.';
        })
        .finally(function () { clearTimeout(timer); submit.disabled = false; submit.textContent = 'Ücretsiz Ön Değerlendirme İste'; });
    });
  });
})();
