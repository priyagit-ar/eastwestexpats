// "New to the Netherlands" page: quiz, checklist, flip cards, survival Dutch.
{
  const PAGE_URL = 'https://priyagit-ar.github.io/eastwestexpats/welcome.html';
  const store = {
    get(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  /* ---------- Quiz ---------- */
  const QUESTIONS = [
    { q: "You've just arrived and will stay longer than 4 months. When must you register with your municipality?",
      a: ['Within 5 days', 'Within 1 month', 'Within 4 months'], c: 0,
      why: 'You register in person within 5 days of arriving, together with your partner and children. That is when you get your BSN.' },
    { q: 'What is a BSN?',
      a: ['Your citizen service number', 'A Dutch bank account number', 'A bus and train pass'], c: 0,
      why: 'The BSN (burgerservicenummer) is your personal number for the government, healthcare, your bank and your employer.' },
    { q: 'How long do you have to take out Dutch basic health insurance?',
      a: ['2 weeks', '4 months', '1 year'], c: 1,
      why: 'No later than 4 months after arriving, even if you already have health insurance in India.' },
    { q: 'You feel unwell and it is not an emergency. Who do you usually see first?',
      a: ['The hospital', 'Your GP (huisarts)', 'Any pharmacist'], c: 1,
      why: 'The GP is your first stop and refers you to a specialist when needed. GP visits also do not count towards your yearly own risk (eigen risico).' },
    { q: 'How can you pay for the train, tram or bus?',
      a: ['Only with cash on board', 'Tap your contactless bank card to check in and out', 'Only with a monthly pass'], c: 1,
      why: 'Since June 2023 you can check in and out on all Dutch public transport with a contactless debit or credit card, or your phone. Check out with the same card.' },
    { q: 'What is DigiD?',
      a: ['Your login for government websites', 'A Dutch driving licence', 'A discount card for supermarkets'], c: 0,
      why: 'DigiD is your digital ID for the tax office, your municipality and many healthcare sites. To apply you need a BSN, a phone for SMS and an email address.' },
    { q: 'Roughly how many bicycles are there per person in the Netherlands?',
      a: ['About 0.5', 'About 1.3', 'About 3'], c: 1,
      why: 'There are about 1.3 bicycles for every person. Many families have a city bike, a work bike and a spare.' },
    { q: 'A Dutch friend says your new home is "gezellig". What do they mean?',
      a: ['It is too small', 'It feels cosy and pleasant', 'It is very expensive'], c: 1,
      why: 'Gezellig is one of the most loved Dutch words: cosy, warm, a good atmosphere. It is a real compliment.' },
    { q: 'What number do you call in an emergency?',
      a: ['100', '112', '911'], c: 1,
      why: '112 is the emergency number for police, ambulance and fire across the Netherlands and the rest of the EU.' },
    { q: 'On the B1 civic integration route, how long do you have to reach B1 Dutch?',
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
    let i = 0, score = 0, answered = false;
    const render = () => {
      if (i >= QUESTIONS.length) return renderResult();
      const item = QUESTIONS[i];
      answered = false;
      quiz.innerHTML = `
        <div class="q-top"><span class="q-count">Question ${i + 1} of ${QUESTIONS.length}</span>
          <span class="q-bar" aria-hidden="true"><span style="width:${(i / QUESTIONS.length) * 100}%"></span></span></div>
        <fieldset class="q-set">
          <legend class="q-q" tabindex="-1">${esc(item.q)}</legend>
          <div class="q-opts">${item.a.map((t, k) => `<button type="button" class="q-opt" data-k="${k}">${esc(t)}</button>`).join('')}</div>
        </fieldset>
        <div class="q-feedback" aria-live="polite"></div>`;
      quiz.querySelector('.q-q').focus({ preventScroll: true });
    };
    const choose = k => {
      if (answered) return;
      answered = true;
      const item = QUESTIONS[i], right = k === item.c;
      if (right) score++;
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
      if (e.target.closest('.q-next')) { i++; render(); return; }
      if (e.target.closest('.q-again')) { i = 0; score = 0; render(); }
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
    const bar = document.querySelector('.meter span'), label = document.querySelector('.meter-label');
    const update = () => {
      const done = tasks.filter(t => t.checked).length;
      bar.style.width = `${(done / tasks.length) * 100}%`;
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

  /* ---------- Flip cards ---------- */
  const CARDS = [
    { t: 'Getting around', k: 'Autorickshaws, buses and a lot of horns.', n: 'Bikes everywhere. Stay off the red bike path (fietspad) when you walk, and use your bell, not your voice.' },
    { t: 'Dinner time', k: 'Dinner at 9 or later, and nobody minds.', n: 'Dinner around 6pm. Invite friends for 8 and they may have eaten already.' },
    { t: 'Birthdays', k: 'Payasam, sweets and a call from every relative.', n: 'You congratulate everyone in the room, not just the birthday person: "Gefeliciteerd!"' },
    { t: 'Festivals', k: 'Onam sadhya, Vishu kani, Christmas stars.', n: "King's Day turns the whole country orange in April, and Sinterklaas brings gifts on 5 December." },
    { t: 'Rain', k: 'Monsoon arrives, and you know it is coming.', n: 'Drizzle can come on any day of the year. Pack a rain jacket, not an umbrella: the wind wins.' },
    { t: 'Saying what you mean', k: 'A polite "we will see" can mean no.', n: 'People are direct. A clear "no" is not rude, it is just honest.' },
    { t: 'Making plans', k: 'Drop in any time, there is always food.', n: '"Let me check my agenda." Visits are often planned weeks ahead, even with family.' },
    { t: 'Lunch', k: 'Rice, curry, thoran and pickle.', n: 'A cheese sandwich (boterham) and a glass of milk. Bring your lunchbox to work.' }
  ];
  const flips = document.querySelector('[data-flips]');
  if (flips) {
    flips.innerHTML = CARDS.map((c, n) => `
      <button type="button" class="flip" aria-pressed="false" aria-label="${esc(c.t)}: show the Dutch side">
        <span class="flip-in">
          <span class="face front"><span class="tag k">In Kerala</span><b>${esc(c.t)}</b><span>${esc(c.k)}</span><span class="hint">Tap to see the Netherlands</span></span>
          <span class="face back"><span class="tag n">In the Netherlands</span><b>${esc(c.t)}</b><span>${esc(c.n)}</span></span>
        </span>
      </button>`).join('');
    flips.addEventListener('click', e => {
      const card = e.target.closest('.flip');
      if (!card) return;
      const on = card.getAttribute('aria-pressed') !== 'true';
      card.setAttribute('aria-pressed', on);
      const title = card.querySelector('b').textContent;
      card.setAttribute('aria-label', `${title}: ${on ? 'show the Kerala side' : 'show the Dutch side'}`);
    });
  }

  /* ---------- Survival Dutch ---------- */
  const PHRASES = [
    ['Hallo', 'HAH-loh', 'Hello'],
    ['Goedemorgen', 'KHOO-duh-mor-khun', 'Good morning'],
    ['Dank je wel', 'DAHNK yuh vel', 'Thank you'],
    ['Alsjeblieft', 'AHL-shuh-bleeft', 'Please, or here you go'],
    ['Spreekt u Engels?', 'SPRAYKT oo ENG-uls', 'Do you speak English?'],
    ['Ik begrijp het niet', 'ik buh-KHRAIP ut neet', "I don't understand"],
    ['Hoeveel kost dit?', 'HOO-vayl kost dit', 'How much is this?'],
    ['Waar is het station?', 'vahr is ut stah-SHON', 'Where is the station?'],
    ['Gezellig!', 'khuh-ZEL-ikh', 'Cosy, nice, a good atmosphere'],
    ['Lekker', 'LEK-ker', 'Tasty, or nice'],
    ['Fijne dag!', 'FAY-nuh dahkh', 'Have a nice day'],
    ['Doei!', 'DOO-ee', 'Bye (casual)']
  ];
  const list = document.querySelector('[data-phrases]');
  if (list) {
    const synth = 'speechSynthesis' in window ? window.speechSynthesis : null;
    let voice = null;
    const pickVoice = () => {
      if (!synth) return;
      voice = synth.getVoices().find(v => /^nl(-|_|$)/i.test(v.lang)) || null;
      list.classList.toggle('no-voice', !voice);
      const note = document.querySelector('[data-voice-note]');
      if (note) note.hidden = !!voice;
    };
    list.innerHTML = PHRASES.map(([nl, say, en], n) => `
      <li>
        <button type="button" class="say" data-n="${n}" aria-label="Play: ${esc(nl)}">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z" fill="currentColor"/></svg>
        </button>
        <span class="nl" lang="nl">${esc(nl)}</span>
        <span class="say-it">${esc(say)}</span>
        <span class="en">${esc(en)}</span>
      </li>`).join('');
    if (synth) {
      pickVoice();
      synth.addEventListener?.('voiceschanged', pickVoice);
    } else {
      list.classList.add('no-voice');
      const note = document.querySelector('[data-voice-note]');
      if (note) note.hidden = false;
    }
    list.addEventListener('click', e => {
      const b = e.target.closest('.say');
      if (!b || !synth || !voice) return;
      synth.cancel();
      const u = new SpeechSynthesisUtterance(PHRASES[+b.dataset.n][0]);
      u.voice = voice; u.lang = voice.lang; u.rate = 0.85;
      list.querySelectorAll('.say.playing').forEach(x => x.classList.remove('playing'));
      b.classList.add('playing');
      u.onend = u.onerror = () => b.classList.remove('playing');
      synth.speak(u);
    });
  }
}
