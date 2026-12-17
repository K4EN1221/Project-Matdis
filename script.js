const progressBar = document.querySelector("#reading-progress");
const sections = Array.from(document.querySelectorAll("main section[id]"));
const navigationLinks = Array.from(document.querySelectorAll(".site-nav a"));
const yearLabel = document.querySelector("#year");

function updateReadingProgress() {
  const scrollableHeight = document.documentElement.scrollHeight - window.innerHeight;
  const progress = scrollableHeight > 0 ? (window.scrollY / scrollableHeight) * 100 : 0;
  progressBar.style.width = `${Math.min(progress, 100)}%`;
}

window.addEventListener("scroll", updateReadingProgress, { passive: true });
window.addEventListener("resize", updateReadingProgress);
updateReadingProgress();

const sectionObserver = new IntersectionObserver(
  (entries) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;

      navigationLinks.forEach((link) => {
        link.classList.toggle("is-active", link.hash === `#${entry.target.id}`);
      });
    }
  },
  { rootMargin: "-25% 0px -65% 0px" },
);

sections.forEach((section) => sectionObserver.observe(section));
yearLabel.textContent = String(new Date().getFullYear());