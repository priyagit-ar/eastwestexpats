// "New to the Netherlands" page: quiz, checklist, survival Dutch.
{
  const PAGE_URL = 'https://priyagit-ar.github.io/eastwestexpats/welcome.html';
  const store = {
    get(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  /* ---------- Quiz ---------- */
  const QUESTIONS = [
    { tile: 'hall', q: "You've just arrived and will stay longer than 4 months. When must you register with your municipality?",
      a: ['Within 5 days', 'Within 1 month', 'Within 4 months'], c: 0,
      why: 'You register in person within 5 days of arriving, together with your partner and children. That is when you get your BSN.' },
    { tile: 'card', q: 'What is a BSN?',
      a: ['Your citizen service number', 'A Dutch bank account number', 'A bus and train pass'], c: 0,
      why: 'The BSN (burgerservicenummer) is your personal number for the government, healthcare, your bank and your employer.' },
    { tile: 'umbrella', q: 'How long do you have to take out Dutch basic health insurance?',
      a: ['2 weeks', '4 months', '1 year'], c: 1,
      why: 'No later than 4 months after arriving, even if you already have health insurance in India.' },
    { tile: 'steth', q: 'You feel unwell and it is not an emergency. Who do you usually see first?',
      a: ['The hospital', 'Your GP (huisarts)', 'Any pharmacist'], c: 1,
      why: 'The GP is your first stop and refers you to a specialist when needed. GP visits also do not count towards your yearly own risk (eigen risico).' },
    { tile: 'tram', q: 'How can you pay for the train, tram or bus?',
      a: ['Only with cash on board', 'Tap your contactless bank card to check in and out', 'Only with a monthly pass'], c: 1,
      why: 'Since June 2023 you can check in and out on all Dutch public transport with a contactless debit or credit card, or your phone. Check out with the same card.' },
    { tile: 'phone', q: 'What is DigiD?',
      a: ['Your login for government websites', 'A Dutch driving licence', 'A discount card for supermarkets'], c: 0,
      why: 'DigiD is your digital ID for the tax office, your municipality and many healthcare sites. To apply you need a BSN, a phone for SMS and an email address.' },
    { tile: 'bike', q: 'Roughly how many bicycles are there per person in the Netherlands?',
      a: ['About 0.5', 'About 1.3', 'About 3'], c: 1,
      why: 'There are about 1.3 bicycles for every person. Many families have a city bike, a work bike and a spare.' },
    { tile: 'tea', q: 'A Dutch friend says your new home is "gezellig". What do they mean?',
      a: ['It is too small', 'It feels cosy and pleasant', 'It is very expensive'], c: 1,
      why: 'Gezellig is one of the most loved Dutch words: cosy, warm, a good atmosphere. It is a real compliment.' },
    { tile: 'siren', q: 'What number do you call in an emergency?',
      a: ['100', '112', '911'], c: 1,
      why: '112 is the emergency number for police, ambulance and fire across the Netherlands and the rest of the EU.' },
    { tile: 'book', q: 'On the B1 civic integration route, how long do you have to reach B1 Dutch?',
      a: ['1 year', 'Up to 3 years', '10 years'], c: 1,
      why: 'Newcomers on the B1 route aim to reach B1 Dutch within a maximum of 3 years. Not everyone has to integrate, so check your letter from DUO.' }
  ];
  const RESULTS = [
    { min: 9, title: 'Practically Dutch', text: 'You know your gemeente from your huisarts. Lekker bezig, well done!' },
    { min: 6, title: 'Getting there', text: 'A solid start. The checklist below fills in the gaps.' },
    { min: 0, title: 'Welcome to the Netherlands', text: 'Everyone starts somewhere. Work through the checklist below, and we are happy to help.' }
  ];

  const quiz = document.querySelector('[data-quiz]');
  if (quiz) {
    let i = 0, score = 0, answered = false, started = false;
    const wall = document.querySelector('[data-wall]'), slots = wall.querySelector('ol');
    const tileImg = t => `<img src="assets/art/tile-${t}.svg" alt="" width="120" height="120">`;
    const deco = t => `<li class="deco" aria-hidden="true">${tileImg(t)}</li>`;
    const clearWall = () => { slots.innerHTML = QUESTIONS.map((_, k) => `<li><span class="sr">Question ${k + 1}</span></li>`).join('') + deco('palm') + deco('tulip'); };
    wall.hidden = false;
    clearWall();
    const render = () => {
      if (i >= QUESTIONS.length) return renderResult();
      const item = QUESTIONS[i];
      answered = false;
      quiz.innerHTML = `
        <div class="q-set" role="group" aria-labelledby="q-title">
          <div class="q-head">
            <div>
              <p class="q-count">Question ${i + 1} of ${QUESTIONS.length}</p>
              <h3 class="q-q" id="q-title" tabindex="-1">${esc(item.q)}</h3>
            </div>
            ${tileImg(item.tile)}
          </div>
          <div class="q-opts">${item.a.map((t, k) => `<button type="button" class="q-opt" data-k="${k}">${esc(t)}</button>`).join('')}</div>
        </div>
        <div class="q-feedback" aria-live="polite"></div>`;
      [...slots.children].forEach((li, k) => li.classList.toggle('now', k === i));
      if (started) quiz.querySelector('.q-q').focus({ preventScroll: true });
      started = true;
    };
    // On a phone the next question starts above the button you just tapped
    const keepInView = () => {
      const target = i >= QUESTIONS.length ? quiz.closest('.quiz-row') : quiz;
      if (target.getBoundingClientRect().top < 72) target.scrollIntoView();
    };
    const choose = k => {
      if (answered) return;
      answered = true;
      const item = QUESTIONS[i], right = k === item.c;
      if (right) score++;
      const slot = slots.children[i];
      slot.className = right ? 'set' : 'miss';
      slot.innerHTML = tileImg(item.tile) + `<span class="sr">Question ${i + 1}: ${right ? 'tile won' : 'missed'}</span>`;
      quiz.querySelectorAll('.q-opt').forEach(b => {
        const n = +b.dataset.k;
        b.disabled = true;
        if (n === item.c) b.classList.add('right');
        if (n === k && !right) b.classList.add('wrong');
        if (n === k) b.setAttribute('aria-pressed', 'true');
      });
      const last = i === QUESTIONS.length - 1;
      quiz.querySelector('.q-feedback').innerHTML = `
        <p class="q-verdict ${right ? 'ok' : 'no'}">${right ? 'Correct!' : 'Not quite.'}</p>
        <p>${esc(item.why)}</p>
        <button type="button" class="btn btn-solid q-next">${last ? 'See my score' : 'Next question'}</button>`;
      quiz.querySelector('.q-next').focus();
    };
    const renderResult = () => {
      const r = RESULTS.find(x => score >= x.min);
      const best = Math.max(score, store.get('ewes-quiz-best') ?? 0);
      store.set('ewes-quiz-best', best);
      const share = `I scored ${score}/${QUESTIONS.length} on the "Are you ready for Dutch life?" quiz from East West Expat Services. Can you beat me? ${PAGE_URL}#quiz`;
      quiz.innerHTML = `
        <div class="q-result">
          <p class="q-score" aria-hidden="true">${score}<small>/${QUESTIONS.length}</small></p>
          <h3 tabindex="-1">${esc(r.title)}</h3>
          <p>You scored ${score} out of ${QUESTIONS.length}. ${esc(r.text)}</p>
          ${best > score ? `<p class="q-best">Your best so far: ${best}/${QUESTIONS.length}</p>` : ''}
          <div class="q-actions">
            <a class="btn btn-wa" href="https://wa.me/?text=${encodeURIComponent(share)}" target="_blank" rel="noopener"><svg aria-hidden="true"><use href="#i-wa"/></svg>Share on WhatsApp</a>
            <button type="button" class="btn btn-ghost q-again">Play again</button>
          </div>
        </div>`;
      quiz.querySelector('h3').focus({ preventScroll: true });
      if (score >= 9) confetti(quiz);
    };
    quiz.addEventListener('click', e => {
      const opt = e.target.closest('.q-opt');
      if (opt) return choose(+opt.dataset.k);
      if (e.target.closest('.q-next')) { i++; render(); keepInView(); return; }
      if (e.target.closest('.q-again')) { i = 0; score = 0; clearWall(); render(); keepInView(); }
    });
    render();
  }

  // A short burst in the logo colours for a high score (skipped when motion is reduced)
  function confetti(host) {
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const colours = ['#F28C28', '#6FAE2E', '#1F9BD7', '#D81B78', '#1E3F8F'];
    const layer = document.createElement('div');
    layer.className = 'confetti';
    layer.setAttribute('aria-hidden', 'true');
    for (let n = 0; n < 60; n++) {
      const s = document.createElement('i');
      s.style.cssText = `left:${Math.random() * 100}%;background:${colours[n % 5]};animation-delay:${Math.random() * 0.4}s;--x:${(Math.random() - 0.5) * 160}px;--r:${Math.random() * 720}deg`;
      layer.appendChild(s);
    }
    host.appendChild(layer);
    setTimeout(() => layer.remove(), 2600);
  }

  /* ---------- Checklist ---------- */
  const tasks = [...document.querySelectorAll('.tasks input[type=checkbox]')];
  if (tasks.length) {
    const KEY = 'ewes-checklist';
    const saved = store.get(KEY) || {};
    const meter = document.querySelector('.meter'), label = document.querySelector('.meter-label');
    const update = () => {
      const done = tasks.filter(t => t.checked).length;
      meter.style.setProperty('--p', done / tasks.length);
      label.textContent = done === tasks.length ? `All ${tasks.length} done. Welkom in Nederland!` : `${done} of ${tasks.length} done`;
    };
    tasks.forEach(t => {
      t.checked = !!saved[t.id];
      t.addEventListener('change', () => {
        const s = store.get(KEY) || {};
        s[t.id] = t.checked;
        store.set(KEY, s);
        update();
      });
    });
    document.querySelector('[data-reset]')?.addEventListener('click', () => {
      tasks.forEach(t => (t.checked = false));
      store.set(KEY, {});
      update();
    });
    update();
  }

  /* ---------- Survival Dutch (text only) ---------- */
  const PHRASES = [
    ['Hallo', 'HAH-loh', 'Hello'],
    ['Goedemorgen', 'KHOO-duh-mor-khun', 'Good morning'],
    ['Dank je wel', 'DAHNK yuh vel', 'Thank you'],
    ['Alsjeblieft', 'AHL-shuh-bleeft', 'Please, or here you go'],
    ['Spreekt u Engels?', 'SPRAYKT oo ENG-uls', 'Do you speak English?'],
    ['Ik begrijp het niet', 'ik buh-KHRAIP ut neet', "I don't understand"],
    ['Hoeveel kost dit?', 'HOO-fayl kost dit', 'How much is this?'],
    ['Waar is het station?', 'vahr is ut stah-SHON', 'Where is the station?'],
    ['Gezellig!', 'khuh-ZEL-ikh', 'Cosy, nice, a good atmosphere'],
    ['Lekker', 'LEK-ker', 'Tasty, or nice'],
    ['Fijne dag!', 'FAY-nuh dahkh', 'Have a nice day'],
    ['Doei!', 'DOO-ee', 'Bye (casual)']
  ];
  const list = document.querySelector('[data-phrases]');
  if (list) {
    list.innerHTML = PHRASES.map(([nl, say, en]) => `
      <li>
        <span class="nl" lang="nl">${esc(nl)}</span>
        <span class="say-it">${esc(say)}</span>
        <span class="en">${esc(en)}</span>
      </li>`).join('');
  }
}
