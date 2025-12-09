// 간단 유틸
const qs  = (sel, el=document) => el.querySelector(sel);
const qsa = (sel, el=document) => Array.from(el.querySelectorAll(sel));

// 카드 렌더링
function renderCards(items) {
  const grid = qs("#productGrid");
  grid.innerHTML = items.map((it, idx) => {
    const imgSrc = it.image || "/static/images/placeholder.png"; // ✅ fallback
    return `
      <article class="card" data-skins="${it.skins.join(' ')}">
        <div class="card__thumb">
          <div class="card__rank"><b>${String(idx+1).padStart(2, "0")}</b> TOP</div>
          <button class="card__like" aria-label="like">❤</button>
          <img class="thumb-img" src="${imgSrc}" alt="${it.name}" loading="lazy" />
        </div>
        <div class="card__body">
          <div class="card__brand">${it.brand}</div>
          <div class="card__name">${it.name}</div>
          <div class="card__tags">
            ${it.badges.map(b => `<span class="badge ${b.includes('안전성') ? 'badge--green' : ''}">${b}</span>`).join('')}
          </div>
          <div class="card__meta">${it.meta}</div>

          <div class="card__price">
            <div class="price__sale">${it.price_sale}</div>
            <div class="price__orig">${it.price_orig}</div>
            <div class="price__rate">-${it.rate}</div>
          </div>

          <div class="card__cta">
            <button class="btn btn--cart">담기</button>
            <button class="btn btn--ghost">비교</button>
          </div>
        </div>
      </article>
    `;
  }).join("");

  // 좋아요 토글
  qsa(".card__like").forEach(btn =>
    btn.addEventListener("click", e => e.currentTarget.classList.toggle("is-active"))
  );
}


// 데이터 로드 + 필터
async function init() {
  const res = await fetch("/api/top8");
  const { items } = await res.json();

  renderCards(items);

  // 피부타입 탭
  const tabs = qsa(".oy-tab");
  tabs.forEach(tab => tab.addEventListener("click", () => {
    tabs.forEach(t => t.classList.remove("is-selected"));
    tab.classList.add("is-selected");
    const skin = tab.dataset.skin;

    qsa("#productGrid .card").forEach(card => {
      const set = card.getAttribute("data-skins").split(" ");
      card.style.display = (skin === "all" || set.includes(skin)) ? "" : "none";
    });
  }));

  // (옵션) sort 셀렉트 – 데모로 sale 비율 우선 정렬
  qs("#sort").addEventListener("change", e => {
    const val = e.target.value;
    let sorted = [...items];
    if (val === "sale") {
      sorted.sort((a,b)=> parseInt(b.rate) - parseInt(a.rate));
    }
    // 가격 정렬은 문자열/통화 파싱 필요. MVP에선 생략 또는 후처리.
    renderCards(sorted);
  });
}

// Dropdown toggle (mobile & a11y)
(function () {
  const items = document.querySelectorAll('.nav__item.nav__has-dropdown > .nav__link');

  items.forEach(btn => {
    btn.addEventListener('click', (e) => {
      // 토글
      const expanded = btn.getAttribute('aria-expanded') === 'true';
      closeAll(); // 다른 드롭다운 닫기
      btn.setAttribute('aria-expanded', String(!expanded));
      const panel = btn.parentElement.querySelector('.nav__dropdown');
      if (panel) {
        panel.style.opacity = expanded ? '0' : '1';
        panel.style.pointerEvents = expanded ? 'none' : 'auto';
        panel.style.transform = expanded
          ? panel.style.transform.replace(' translateY(0)', ' translateY(-6px)')
          : panel.style.transform.replace(' translateY(-6px)', ' translateY(0)');
      }
      e.stopPropagation();
    });
  });

  // 바깥 클릭/ESC 닫기
  document.addEventListener('click', closeAll);
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') closeAll();
  });

  function closeAll() {
    document.querySelectorAll('.nav__item.nav__has-dropdown > .nav__link[aria-expanded="true"]')
      .forEach(openBtn => openBtn.setAttribute('aria-expanded', 'false'));
    document.querySelectorAll('.nav__dropdown').forEach(p => {
      p.style.opacity = '0';
      p.style.pointerEvents = 'none';
      // translateX 값은 그대로 두고 Y만 살짝 올려서 숨김
      if (!p.style.transform.includes('translateY')) {
        p.style.transform += ' translateY(-6px)';
      } else {
        p.style.transform = p.style.transform.replace(' translateY(0)', ' translateY(-6px)');
      }
    });
  }
})();

// Smooth anchor
document.querySelectorAll('.oy-toc__list a').forEach(a=>{
  a.addEventListener('click', (e)=>{
    const id = a.getAttribute('href');
    if (id.startsWith('#')) {
      e.preventDefault();
      document.querySelector(id)?.scrollIntoView({behavior:'smooth', block:'start'});
    }
  });
});

async function init() {
  // ✅ 홈(index.html)에만 작동하도록
  const grid = document.querySelector("#productGrid");
  if (!grid) return;

  const res = await fetch("/api/top8");
  const { items } = await res.json();
  renderCards(items);
  // ...
}



init();
