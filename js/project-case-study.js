/**
 * Shared renderer for canonical portfolio project case studies.
 *
 * Data source:
 *   window.JOEFEL_KNOWLEDGE.projects
 *
 * The renderer owns presentation behavior.
 * The knowledge file remains the single source of truth.
 */
class ProjectCaseStudy {
    constructor(knowledge) {
        this.knowledge = knowledge;
        this.projects = Array.isArray(knowledge?.projects)
            ? knowledge.projects
            : [];
    }

    getSlug() {
        const params = new URLSearchParams(window.location.search);
        const querySlug = params.get("project");

        if (querySlug) {
            return querySlug.trim().toLowerCase();
        }

        const path = window.location.pathname
            .replace(/\/+$/, "")
            .split("/")
            .filter(Boolean);

        return path[path.length - 1]?.replace(/\.html$/, "").toLowerCase() || "";
    }

    findProject(slug) {
        return this.projects.find(
            (project) => project?.caseStudy?.slug === slug
        );
    }

    escape(value) {
        const element = document.createElement("div");
        element.textContent = String(value ?? "");
        return element.innerHTML;
    }

    renderList(items) {
        if (!Array.isArray(items) || items.length === 0) {
            return "";
        }

        return `
            <ul class="case-study-list">
                ${items.map((item) => `
                    <li>${this.escape(item)}</li>
                `).join("")}
            </ul>
        `;
    }

    renderSection(label, title, content, wide = false) {
        return `
            <section class="case-study-section${wide ? " case-study-section--wide" : ""}">
                <p class="case-study-section-label">${this.escape(label)}</p>
                <h2 class="case-study-section-title">${this.escape(title)}</h2>
                ${content}
            </section>
        `;
    }

    render(project) {
        const study = project.caseStudy;

        document.title = `${project.name} — Joefel Lato`;

        const root = document.querySelector("#case-study-app");

        if (!root) {
            return;
        }

        root.innerHTML = `
            <div class="case-study-page">
                <main class="case-study-shell">
                    <a class="case-study-back" href="../index.html#projects">
                        ← Back to Projects
                    </a>

                    <header class="case-study-header">
                        <p class="case-study-eyebrow">
                            ${this.escape(project.type)}
                        </p>

                        <h1 class="case-study-title">
                            ${this.escape(project.name)}
                        </h1>

                        <p class="case-study-summary">
                            ${this.escape(study.overview)}
                        </p>

                        <div class="case-study-meta" aria-label="Project metadata">
                            <span class="case-study-meta-item">
                                ${this.escape(project.status)}
                            </span>

                            <span class="case-study-meta-item">
                                ${this.escape(project.type)}
                            </span>
                        </div>
                    </header>

                    <div class="case-study-grid">
                        ${this.renderSection(
                            "01",
                            "The Problem",
                            `<p class="case-study-section-text">${this.escape(study.problem)}</p>`
                        )}

                        ${this.renderSection(
                            "02",
                            "The Approach",
                            `<p class="case-study-section-text">${this.escape(study.approach)}</p>`
                        )}

                        ${this.renderSection(
                            "03",
                            "System Architecture",
                            `<div class="case-study-architecture">${this.escape(study.architecture)}</div>`,
                            true
                        )}

                        ${this.renderSection(
                            "04",
                            "Key Features",
                            this.renderList(study.features)
                        )}

                        ${this.renderSection(
                            "05",
                            "Engineering",
                            this.renderList(study.engineering)
                        )}

                        ${this.renderSection(
                            "06",
                            "What I Learned",
                            this.renderList(study.learnings)
                        )}

                        ${this.renderSection(
                            "07",
                            "Current Status",
                            `<p class="case-study-section-text">${this.escape(study.currentStatus)}</p>`
                        )}
                    </div>

                    <footer class="case-study-footer" aria-label="Case study navigation">
                        <a class="case-study-nav" href="../index.html#projects">
                            All Projects
                        </a>

                        ${this.renderProjectNavigation(project)}
                    </footer>
                </main>
            </div>
        `;
    }

    renderProjectNavigation(currentProject) {
        return this.projects
            .filter((project) => project?.caseStudy?.slug)
            .filter((project) => project.name !== currentProject.name)
            .map((project) => `
                <a
                    class="case-study-nav"
                    href="./${encodeURIComponent(project.caseStudy.slug)}.html"
                >
                    ${this.escape(project.name)}
                </a>
            `)
            .join("");
    }

    renderError(message) {
        const root = document.querySelector("#case-study-app");

        if (!root) {
            return;
        }

        root.innerHTML = `
            <main class="case-study-shell">
                <a class="case-study-back" href="../index.html#projects">
                    ← Back to Projects
                </a>

                <div class="case-study-error">
                    ${this.escape(message)}
                </div>
            </main>
        `;
    }

    init() {
        const slug = this.getSlug();

        if (!slug) {
            this.renderError("No project case study was specified.");
            return;
        }

        const project = this.findProject(slug);

        if (!project?.caseStudy) {
            this.renderError("Project case study not found.");
            return;
        }

        this.render(project);
    }
}

document.addEventListener("DOMContentLoaded", () => {
    if (!window.JOEFEL_KNOWLEDGE) {
        const renderer = new ProjectCaseStudy({});
        renderer.renderError("Portfolio knowledge is unavailable.");
        return;
    }

    const renderer = new ProjectCaseStudy(window.JOEFEL_KNOWLEDGE);
    renderer.init();
});
