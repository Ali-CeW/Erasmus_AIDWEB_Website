(function () {
  const categoryPages = [
    { file: "design.html", label: "Design tools" },
    { file: "content.html", label: "Content tools" },
    { file: "visual.html", label: "Visual tools" },
    { file: "code.html", label: "Code tools" },
    { file: "automation.html", label: "Automation tools" },
    { file: "marketing.html", label: "Marketing tools" }
  ];

  function currentFile() {
    const file = window.location.pathname.split("/").pop().toLowerCase();
    return file || "index.html";
  }

  function pointCategoryLinksToFirstPage() {
    document.querySelectorAll('a[href="categories.html"], a[href="./categories.html"]').forEach((link) => {
      link.setAttribute("href", "design.html");
    });
  }

  function addCategoryNavigation(file) {
    const activeIndex = categoryPages.findIndex((page) => page.file === file);
    if (activeIndex === -1 || document.querySelector(".category-nav")) {
      return;
    }

    const prev = categoryPages[(activeIndex - 1 + categoryPages.length) % categoryPages.length];
    const next = categoryPages[(activeIndex + 1) % categoryPages.length];
    const nav = document.createElement("nav");
    nav.className = "category-nav";
    nav.setAttribute("aria-label", "Category navigation");
    nav.innerHTML = `
      <a class="category-nav__button category-nav__button--prev" href="${prev.file}" aria-label="Previous category: ${prev.label}">
        &lsaquo;<span class="sr-only">Previous category: ${prev.label}</span>
      </a>
      <a class="category-nav__button category-nav__button--next" href="${next.file}" aria-label="Next category: ${next.label}">
        &rsaquo;<span class="sr-only">Next category: ${next.label}</span>
      </a>
    `;
    document.body.appendChild(nav);
  }

  document.addEventListener("DOMContentLoaded", function () {
    const file = currentFile();

    if (file === "categories.html") {
      window.location.replace("design.html");
      return;
    }

    pointCategoryLinksToFirstPage();
    addCategoryNavigation(file);

  // Language switch logic (Url redirect for Django i18n)
  const navs = document.querySelectorAll('.nav');
  navs.forEach(nav => {
    const switcherHtml = `
      <div class="lang-switcher" aria-label="Change language">
        <button class="lang-btn" data-lang="nl" onclick="window.changeLanguage('nl')">NL</button>
        <button class="lang-btn" data-lang="en" onclick="window.changeLanguage('en')">EN</button>
        <button class="lang-btn" data-lang="tr" onclick="window.changeLanguage('tr')">TR</button>
      </div>
    `;
    if (!nav.querySelector('.lang-switcher')) {
      nav.insertAdjacentHTML('beforeend', switcherHtml);
    }
  });

  // Get current language from URL (e.g. /tr/about.html)
  const pathParts = window.location.pathname.split('/');
  let currentLang = 'en';
  if (pathParts[1] === 'tr' || pathParts[1] === 'en' || pathParts[1] === 'nl') {
    currentLang = pathParts[1];
  }

  document.querySelectorAll('.lang-btn').forEach(btn => {
    if (btn.dataset.lang === currentLang) btn.classList.add('active');
  });
  updateImagesForLang(currentLang);
});

window.changeLanguage = function(lang) {
  const pathParts = window.location.pathname.split('/');
  if (pathParts[1] === 'tr' || pathParts[1] === 'en' || pathParts[1] === 'nl') {
    pathParts[1] = lang;
  } else {
    // If not prefixed, add it
    pathParts.splice(1, 0, lang);
  }
  window.location.href = `${pathParts.join('/') || '/'}${window.location.search}${window.location.hash}`;
};

function updateImagesForLang(lang) {
  const images = document.querySelectorAll('img');
  images.forEach(img => {
    let src = img.getAttribute('src');
    if (src && src.includes('images/')) {
      if (/images\/(?:genel|template)\//.test(src)) {
        return;
      }
      const newSrc = src.replace(/images\/(?:tr\/|en\/|nl\/)?/, `images/${lang}/`);
      if (newSrc !== src) {
        img.setAttribute('src', newSrc);
      }
    }
  });
}
})();
