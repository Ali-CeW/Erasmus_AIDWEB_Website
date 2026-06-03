const { chromium } = require("playwright");
const fs = require("fs");
const path = require("path");

const baseUrl = process.env.BASE_URL || "http://127.0.0.1:8000";
const outDir = path.join(__dirname, "language-responsive-scan");
const languages = ["en", "tr", "nl"];
const pages = [
  { slug: "", name: "index" },
  { slug: "about.html", name: "about" },
  { slug: "design.html", name: "design" },
  { slug: "content.html", name: "content" },
  { slug: "visual.html", name: "visual" },
  { slug: "code.html", name: "code" },
  { slug: "automation.html", name: "automation" },
  { slug: "marketing.html", name: "marketing" },
  { slug: "aioner.html", name: "aioner" }
];
const viewports = [
  { width: 390, height: 1200, name: "mobile" },
  { width: 768, height: 1024, name: "tablet" },
  { width: 1440, height: 1200, name: "desktop" }
];

fs.mkdirSync(outDir, { recursive: true });

function pageUrl(lang, slug) {
  return `${baseUrl}/${lang}/${slug}`;
}

(async () => {
  const browser = await chromium.launch();
  const report = [];

  for (const viewport of viewports) {
    const context = await browser.newContext({ viewport });

    for (const lang of languages) {
      for (const pageMeta of pages) {
        const page = await context.newPage();
        const url = pageUrl(lang, pageMeta.slug);
        const id = `${pageMeta.name}-${lang}-${viewport.width}x${viewport.height}`;

        await page.goto(url, { waitUntil: "networkidle", timeout: 45000 });
        await page.waitForTimeout(450);

        const result = await page.evaluate(() => {
          const viewportWidth = window.innerWidth;
          const root = document.documentElement;
          const selectors = [
            ".site-header",
            ".brand",
            ".nav",
            ".nav a",
            ".lang-switcher",
            ".hero__title",
            ".hero__copy",
            ".quick-find__panel",
            ".quick-link",
            ".about__title",
            ".about__more",
            ".apps-heading",
            ".app-card",
            ".footer__inner",
            ".footer__bottom",
            ".footer__list a"
          ];

          const nodes = Array.from(document.querySelectorAll(selectors.join(",")));
          const overflowing = nodes
            .map((node) => {
              const style = window.getComputedStyle(node);
              const rect = node.getBoundingClientRect();
              const text = (node.textContent || "").replace(/\s+/g, " ").trim();
              const visible =
                rect.width > 1 &&
                rect.height > 1 &&
                style.display !== "none" &&
                style.visibility !== "hidden" &&
                Number(style.opacity || 1) > 0.05;

              if (!visible) return null;

              const leftOverflow = Math.max(0, -rect.left);
              const rightOverflow = Math.max(0, rect.right - viewportWidth);
              if (leftOverflow < 1 && rightOverflow < 1) return null;

              return {
                selector:
                  node.className && typeof node.className === "string"
                    ? `.${node.className.split(/\s+/).join(".")}`
                    : node.tagName.toLowerCase(),
                text: text.slice(0, 90),
                left: Math.round(rect.left),
                right: Math.round(rect.right),
                width: Math.round(rect.width),
                leftOverflow: Math.round(leftOverflow),
                rightOverflow: Math.round(rightOverflow)
              };
            })
            .filter(Boolean);

          return {
            title: document.title,
            path: window.location.pathname,
            rootScrollWidth: root.scrollWidth,
            viewportWidth,
            pageOverflow: Math.max(0, root.scrollWidth - viewportWidth),
            overflowing
          };
        });

        await page.screenshot({
          path: path.join(outDir, `${id}.png`),
          fullPage: false
        });

        report.push({ id, lang, page: pageMeta.name, viewport, url, ...result });
        await page.close();
      }
    }

    await context.close();
  }

  fs.writeFileSync(
    path.join(outDir, "report.json"),
    JSON.stringify(report, null, 2),
    "utf8"
  );

  const problematic = report.filter(
    (item) => item.pageOverflow > 1 || item.overflowing.length
  );
  console.log(JSON.stringify(problematic, null, 2));
  await browser.close();
})();
