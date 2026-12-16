document.addEventListener("click", event => {
  const link = event.target.closest("a[href]");
  if (!link) return;
  const social = {
    "https://github.com/amiorin": "github_click",
    "https://www.linkedin.com/in/albertomiorin": "linkedin_click"
  };
  const name = link.dataset.event || social[link.href.replace(/\/$/, "")];
  if (name) window.pcsites?.track?.(name, link.dataset.project ? { project: link.dataset.project } : {});
});
