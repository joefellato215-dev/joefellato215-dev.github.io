from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import re
import json
import urllib.error
import urllib.request


app = Flask(__name__)
CORS(
    app,
    resources={
        r"/api/*": {
            "origins": [
                "https://joefellato215-dev.github.io",
                "http://127.0.0.1:8080",
                "http://localhost:8080",
            ]
        }
    },
    methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type"],
)


KNOWLEDGE = {
    "identity": {
        "name": "Joefel Mal-ang Lato",
        "role": "Programmer / Web Developer",
        "summary": (
            "Joefel Mal-ang Lato is a Programmer / Web Developer focused on "
            "building practical, responsive, and modern digital experiences."
        ),
    },

    "philosophy": (
        "Joefel's development philosophy is Build, Learn, Improve. "
        "He focuses on turning ideas into working products, learning through "
        "real development, and continuously refining what already works."
    ),

    "approach": (
        "Joefel prefers practical solutions over unnecessary complexity. "
        "His approach combines development, design, problem-solving, testing, "
        "and continuous improvement."
    ),

    "leadership": {
        "philosophy": (
            "Joefel approaches leadership through responsibility, "
            "critical thinking, careful listening, accountability, "
            "and purposeful action."
        ),
        "principles": [
            "Think deeply before making decisions.",
            "Listen carefully and seek to understand others.",
            "Lead responsibly and remain accountable for decisions.",
            "Treat leadership as service rather than status.",
            "Think independently instead of simply following the crowd.",
            "Use purpose and thoughtful judgment to guide action.",
        ],
        "perspective": (
            "Joefel believes leadership is not about treating leaders "
            "as idols. Leaders should be accountable, responsible, "
            "willing to listen, and focused on serving people while "
            "encouraging critical thinking and independent judgment."
        ),
    },

    "skills": [
        "HTML5",
        "CSS3",
        "JavaScript",
        "Tailwind CSS",
        "Python",
        "Flask",
        "SQLite",
        "Git",
        "GitHub",
        "Figma",
        "Responsive Web Design",
        "UI/UX",
        "REST APIs",
        "E-commerce development",
        "AI and automation",
    ],

    "focus": [
        "Responsive Design",
        "UI Development",
        "E-Commerce",
        "AI & Automation",
        "Full-Stack Web Development",
        "Business Websites",
    ],

    "services": [
        "Business websites",
        "E-commerce platforms",
        "Full-stack web applications",
        "Responsive web interfaces",
        "AI-powered tools",
        "Automation workflows",
    ],

    "process": [
        ("Understand", "Clarify the goal, users, requirements, and what the project needs to accomplish."),
        ("Plan", "Break the idea into practical features, structure, and a clear development path."),
        ("Build", "Develop the interface, backend, database, integrations, and core functionality."),
        ("Improve", "Test, refine, fix issues, and continue improving the product over time."),
    ],

    "projects": {
        "prometheus": {
            "name": "Prometheus Market",
            "aliases": [
                "prometheus",
                "prometheus market",
                "ecommerce",
                "e-commerce",
                "online store",
                "online shop",
                "store",
            ],
            "type": "Full-stack e-commerce platform",
            "status": "In Development",
            "description": (
                "A full-stack e-commerce platform with product management, "
                "shopping cart, checkout, customer accounts, inventory, "
                "order management, analytics, and business intelligence."
            ),
            "technologies": [
                "HTML",
                "JavaScript",
                "Flask",
                "SQLite",
                "Tailwind CSS",
            ],
        },

        "miguel": {
            "name": "Miguel Lechon",
            "aliases": [
                "miguel",
                "miguel lechon",
                "lechon",
                "lechon website",
            ],
            "type": "Client project / business website",
            "status": "Live & maintained",
            "description": (
                "A mobile-first business website for a local lechon brand, "
                "focused on product presentation, pricing, customer inquiries, "
                "ordering, and responsive experiences across devices."
            ),
            "technologies": [
                "HTML5",
                "CSS",
                "JavaScript",
                "Flask",
                "Responsive Design",
            ],
        },

        "oculus": {
            "name": "Oculus AI",
            "aliases": [
                "oculus",
                "oculus ai",
                "ai assistant",
                "voice assistant",
                "assistant",
            ],
            "type": "Personal AI assistant",
            "status": "In Development",
            "description": (
                "A personal AI assistant project exploring voice interaction, "
                "automation, intelligent tools, and web-based control through "
                "Python and Flask."
            ),
            "technologies": [
                "Python",
                "Flask",
                "JavaScript",
                "AI",
                "Automation",
            ],
        },
    },

    "contact": {
        "email": "joefellato215@gmail.com",
        "message": (
            "Joefel is open to meaningful projects and opportunities. "
            "Visitors can contact him through the portfolio contact section "
            "or by email."
        ),
    },
}


GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.environ.get(
    "GEMINI_MODEL",
    "gemini-3.8-flash",
).strip() or "gemini-3.8-flash"

TAVILY_API_KEY = os.environ.get("TAVILY_API_KEY", "").strip()


def search_web_with_tavily(question):
    """
    Retrieve fresh web information through Tavily.

    Tavily is a search/retrieval layer only.
    Gemini remains the sole general-purpose AI provider.
    """
    if not TAVILY_API_KEY:
        return {
            "available": False,
            "results": [],
        }

    payload = {
        "query": question.strip(),
        "search_depth": "basic",
        "max_results": 5,
        "include_answer": False,
    }

    request = urllib.request.Request(
        "https://api.tavily.com/search",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {TAVILY_API_KEY}",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            data = json.loads(
                response.read().decode("utf-8")
            )

        raw_results = data.get("results") or []
        results = []

        for item in raw_results[:5]:
            if not isinstance(item, dict):
                continue

            title = str(item.get("title", "")).strip()
            url = str(item.get("url", "")).strip()
            content = str(item.get("content", "")).strip()

            if not url or not content:
                continue

            results.append({
                "title": title,
                "url": url,
                "content": content[:4000],
            })

        if not results:
            return {
                "available": False,
                "results": [],
            }

        return {
            "available": True,
            "results": results,
        }

    except urllib.error.HTTPError as exc:
        try:
            error_text = exc.read().decode(
                "utf-8",
                errors="replace",
            )
        except Exception:
            error_text = ""

        error_text = error_text.replace("\n", " ").strip()

        print(
            "TAVILY_RUNTIME_ERROR=HTTP"
            + str(exc.code)
            + ": "
            + error_text[:500],
            flush=True,
        )

        return {
            "available": False,
            "results": [],
        }

    except Exception as exc:
        print(
            "TAVILY_RUNTIME_ERROR="
            + type(exc).__name__
            + ": "
            + str(exc).replace("\n", " ")[:500],
            flush=True,
        )

        return {
            "available": False,
            "results": [],
        }


def should_search_web(question):
    """
    Decide whether a general question benefits from fresh web data.

    Portfolio-specific questions are already handled before this layer.
    """
    q = normalize(question)

    return contains_any(q, [
        "latest",
        "today",
        "currently",
        "current",
        "recent",
        "news",
        "this week",
        "this month",
        "this year",
        "2026",
        "2027",
        "what happened",
        "what is happening",
        "recently",
        "newest",
        "up to date",
        "up-to-date",
        "live",
        "now",
    ])


def answer_general_with_gemini(question, history=None):
    """
    General-purpose Gemini provider.

    The API key is read exclusively from the runtime environment.
    It must never be stored in source control.
    """
    api_key = GEMINI_API_KEY

    if not api_key:
        return {
            "available": False,
            "message": "",
            "intent": "general_ai",
            "tool": "gemini",
            "sources": [],
        }

    web_result = {
        "available": False,
        "results": [],
    }

    if should_search_web(question):
        web_result = search_web_with_tavily(question)

    prompt_parts = [
        "You are Joefel AI, a professional portfolio assistant.",
        "Answer the user's general question clearly and accurately.",
        "Do not invent facts about Joefel Lato or his portfolio.",
        "Verified portfolio questions are handled by the portfolio "
        "knowledge system before this provider.",
        "If web research is provided below, use it as evidence for "
        "current or time-sensitive claims.",
        "Do not claim that you searched the web unless web research "
        "is actually provided.",
        "If the supplied web sources do not answer the question, "
        "say so rather than inventing details.",
        "",
        "User question:",
        question.strip(),
    ]

    if web_result["available"]:
        prompt_parts.extend([
            "",
            "Web research results:",
        ])

        for index, result in enumerate(
            web_result["results"],
            1,
        ):
            prompt_parts.extend([
                "",
                f"Source {index}: {result['title']}",
                f"URL: {result['url']}",
                f"Content: {result['content']}",
            ])

    if history:
        history_lines = []

        for item in history[-6:]:
            if not isinstance(item, dict):
                continue

            role = str(item.get("role", "")).strip().lower()
            content = str(item.get("content", "")).strip()

            if role in {"user", "assistant"} and content:
                history_lines.append(f"{role}: {content}")

        if history_lines:
            prompt_parts = [
                "Recent conversation context:",
                *history_lines,
                "",
                *prompt_parts,
            ]

    payload = {
        "contents": [
            {
                "role": "user",
                "parts": [
                    {
                        "text": "\n".join(prompt_parts),
                    }
                ],
            }
        ],
        "generationConfig": {
            "temperature": 0.4,
            "maxOutputTokens": 700,
        },
    }

    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        + GEMINI_MODEL
        + ":generateContent"
    )

    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key,
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=45) as response:
            data = json.loads(
                response.read().decode("utf-8")
            )

        candidates = data.get("candidates") or []

        if not candidates:
            print(
                "GEMINI_RUNTIME_ERROR=NoCandidates",
                flush=True,
            )
            return {
                "available": False,
                "message": "",
                "intent": "general_ai",
                "tool": "gemini",
                "sources": [],
            }

        content = candidates[0].get("content") or {}
        parts = content.get("parts") or []

        answer = "".join(
            str(part.get("text", ""))
            for part in parts
            if isinstance(part, dict) and part.get("text")
        ).strip()

        if not answer:
            print(
                "GEMINI_RUNTIME_ERROR=EmptyResponse",
                flush=True,
            )
            return {
                "available": False,
                "message": "",
                "intent": "general_ai",
                "tool": "gemini",
                "sources": [],
            }

        sources = []

        for result in web_result["results"]:
            url = result.get("url", "").strip()

            if url:
                sources.append({
                    "title": result.get("title", "").strip(),
                    "url": url,
                })

        return {
            "available": True,
            "message": answer,
            "intent": (
                "web_research"
                if web_result["available"]
                else "general_ai"
            ),
            "tool": "gemini",
            "sources": sources,
        }

    except urllib.error.HTTPError as exc:
        try:
            error_text = exc.read().decode(
                "utf-8",
                errors="replace",
            )
        except Exception:
            error_text = ""

        error_text = error_text.replace("\n", " ").strip()

        error_text = re.sub(
            r"AIza[A-Za-z0-9_-]{20,}",
            "[REDACTED_GEMINI_KEY]",
            error_text,
        )

        print(
            "GEMINI_RUNTIME_ERROR=HTTP"
            + str(exc.code)
            + ": "
            + error_text[:500],
            flush=True,
        )
        print(
            "GEMINI_FAILURE_CLASS=HTTPError"
            + "|status="
            + str(exc.code)
            + "|model="
            + GEMINI_MODEL,
            flush=True,
        )

        return {
            "available": False,
            "message": "",
            "intent": "general_ai",
            "tool": "gemini",
            "sources": [],
        }

    except Exception as exc:
        error_type = type(exc).__name__
        error_text = str(exc).replace("\n", " ").strip()

        error_text = re.sub(
            r"AIza[A-Za-z0-9_-]{20,}",
            "[REDACTED_GEMINI_KEY]",
            error_text,
        )

        print(
            "GEMINI_RUNTIME_ERROR="
            + error_type
            + ": "
            + error_text[:500],
            flush=True,
        )
        print(
            "GEMINI_FAILURE_CLASS="
            + error_type
            + "|model="
            + GEMINI_MODEL,
            flush=True,
        )

        return {
            "available": False,
            "message": "",
            "intent": "general_ai",
            "tool": "gemini",
            "sources": [],
        }




def normalize(text):
    return re.sub(r"\s+", " ", (text or "").strip().lower())


def find_project(query):
    q = normalize(query)

    for project in KNOWLEDGE["projects"].values():
        for alias in project["aliases"]:
            if alias in q:
                return project

    return None


def contains_any(text, terms):
    return any(term in text for term in terms)


def contains_any_word(text, terms):
    normalized_text = normalize(text)

    for term in terms:
        normalized_term = normalize(term)
        if not normalized_term:
            continue

        if re.search(
            r"(?<!\w)" + re.escape(normalized_term) + r"(?!\w)",
            normalized_text,
        ):
            return True

    return False


def project_response(project):
    technologies = ", ".join(project["technologies"])

    return (
        f'{project["name"]} is a {project["type"]}. '
        f'{project["description"]} '
        f'Project status: {project["status"]}. '
        f'Key technologies include {technologies}.'
    )


def answer_skills():
    return (
        "Joefel works with "
        + ", ".join(KNOWLEDGE["skills"])
        + ". His main development focus includes responsive design, "
          "UI development, e-commerce, AI and automation, and full-stack "
          "web development."
    )


def answer_services():
    return (
        "Joefel can build "
        + ", ".join(KNOWLEDGE["services"])
        + "."
    )


def answer_process():
    parts = []

    for number, (name, description) in enumerate(KNOWLEDGE["process"], 1):
        parts.append(f"{number}. {name}: {description}")

    return "Joefel's development process is:\n" + "\n".join(parts)


def get_project(name):
    """Return a verified project from portfolio knowledge."""
    if not isinstance(name, str):
        return None

    return find_project(name)


def get_skills():
    """Return Joefel's verified skills."""
    return KNOWLEDGE["skills"]


def get_services():
    """Return Joefel's verified services."""
    return KNOWLEDGE["services"]


def get_process():
    """Return Joefel's verified development process."""
    return KNOWLEDGE["process"]


def get_contact():
    """Return Joefel's verified contact information."""
    return KNOWLEDGE["contact"]


def search_portfolio(query):
    """Search verified portfolio knowledge without inventing information."""
    q = normalize(query)

    if not q:
        return []

    results = []

    project = find_project(q)
    if project:
        results.append({
            "type": "project",
            "name": project["name"],
            "data": project,
        })

    # Phase 3.1: cross-project technology retrieval
    portfolio_technology_context = contains_any(q, [
        "project",
        "projects",
        "portfolio",
        "work",
        "works",
        "technology",
        "technologies",
        "tech stack",
        "uses",
        "use",
        "using",
        "built with",
        "built using",
        "what does",
        "which",
    ])

    for project in KNOWLEDGE["projects"].values():
        for technology in project.get("technologies", []):
            normalized_technology = normalize(technology)

            # Generic AI questions belong to the general AI provider.
            # Treat AI as a portfolio technology only when explicit
            # portfolio/project context is present.
            if normalized_technology == "ai" and not portfolio_technology_context:
                continue

            # Match the complete technology phrase to avoid
            # short-token false positives such as CSS inside
            # a query for Tailwind CSS.
            if normalized_technology and re.search(
                r"(?<!\w)" + re.escape(normalized_technology) + r"(?!\w)",
                q,
            ):
                results.append({
                    "type": "project_technology",
                    "name": project["name"],
                    "technology": technology,
                    "data": project,
                })

    for skill in KNOWLEDGE["skills"]:
        if normalize(skill) in q or q in normalize(skill):
            results.append({
                "type": "skill",
                "name": skill,
            })

    for service in KNOWLEDGE["services"]:
        if normalize(service) in q or q in normalize(service):
            results.append({
                "type": "service",
                "name": service,
            })

    # Prefer the most specific technology phrase when
    # shorter technologies are contained inside longer ones.
    technology_matches = [
        item for item in results
        if item["type"] == "project_technology"
    ]

    if technology_matches:
        max_length = max(
            len(normalize(item["technology"]))
            for item in technology_matches
        )

        results = [
            item for item in results
            if item["type"] != "project_technology"
            or len(normalize(item["technology"])) == max_length
        ]

    return results


def get_last_project(history):
    if not isinstance(history, list):
        return None

    for item in reversed(history):
        if not isinstance(item, dict):
            continue

        content = item.get("content", "")
        if not isinstance(content, str):
            continue

        project = find_project(normalize(content))

        if project:
            return project

    return None


def agent(question, history=None):
    q = normalize(question)

    if not q:
        return {
            "message": "Ask me something about Joefel, his projects, skills, or services.",
            "intent": "empty",
            "tool": None,
        }

    # Phase 20-K-R5-R3: verified portfolio projects list
    if contains_any(q, [
        "what projects has joefel worked on",
        "what projects has joefel built",
        "what projects has joefel created",
        "what projects did joefel work on",
        "what are joefel's projects",
        "what are joefel projects",
        "list joefel projects",
        "list his projects",
        "show me his projects",
        "show joefel projects",
        "joefel projects",
    ]):
        projects = list(KNOWLEDGE["projects"].values())

        project_lines = []
        for project in projects:
            project_lines.append(
                f'{project["name"]} — {project["status"]}. '
                f'{project["description"]}'
            )

        return {
            "message": (
                "Joefel's portfolio projects include:\n"
                + "\n".join(
                    f"{index}. {line}"
                    for index, line in enumerate(project_lines, 1)
                )
            ),
            "intent": "projects_lookup",
            "tool": "get_projects",
        }

    # Phase 3.0: verified project tool
    project = get_project(q)

    if project:
        return {
            "message": project_response(project),
            "intent": "project_lookup",
            "tool": "get_project",
        }

    # Phase 2.2 conversational project context
    last_project = get_last_project(history)

    if last_project and contains_any(q, [
        "tell me more",
        "more about",
        "more details",
        "more detail",
        "that project",
        "this project",
        "that projects",
        "this projects",
        "about that",
        "about this",
        "what did he build",
        "what has he built",
        "what did joefel build",
        "what has joefel built",
    ]):
        return {
            "message": project_response(last_project),
            "intent": "project_followup",
            "tool": "project_context",
        }

    # Phase 5Y: verified leadership knowledge.
    if (
        contains_any_word(q, [
            "leadership",
            "leader",
            "leaders",
            "lead",
        ])
        or contains_any(q, [
            "how does joefel lead",
            "how does he lead",
            "how do you lead",
            "what is joefel's leadership",
            "what is joefel leadership",
            "what does joefel leadership",
            "joefel leadership philosophy",
            "joefel's leadership philosophy",
            "leadership philosophy",
            "leadership principles",
        ])
    ):
        leadership = KNOWLEDGE["leadership"]

        principles = "\n".join(
            f"{index}. {principle}"
            for index, principle in enumerate(
                leadership["principles"],
                1,
            )
        )

        return {
            "message": (
                f'{leadership["philosophy"]}\n\n'
                f'{leadership["perspective"]}\n\n'
                "Leadership principles:\n"
                f'{principles}'
            ),
            "intent": "leadership_lookup",
            "tool": "leadership_lookup",
        }

    if contains_any(q, [
        "philosophy",
        "mindset",
        "approach",
        "developer mindset",
        "why does he build",
        "why do you build",
    ]):
        return {
            "message": (
                f'{KNOWLEDGE["philosophy"]} '
                f'{KNOWLEDGE["approach"]}'
            ),
            "intent": "philosophy_lookup",
            "tool": "philosophy_lookup",
        }

    # Phase 3.0: verified process tool
    if (
        contains_any_word(q, ["process", "workflow"])
        or contains_any(q, [
            "how does he work",
            "how do you work",
            "how does joefel work",
            "development process",
            "how do you build",
        ])
    ):
        process = get_process()
        parts = []

        for number, (name, description) in enumerate(process, 1):
            parts.append(f"{number}. {name}: {description}")

        return {
            "message": "Joefel's development process is:\n" + "\n".join(parts),
            "intent": "process_lookup",
            "tool": "get_process",
        }


    # Phase 20-K-R22-R38: explicit Joefel AI-project routing
    if (
        contains_any_word(q, ["joefel"])
        and contains_any(q, [
            "ai project",
            "ai work",
            "artificial intelligence project",
            "artificial intelligence work",
        ])
    ):
        project = find_project("oculus ai")

        if project:
            return {
                "message": project_response(project),
                "intent": "project_lookup",
                "tool": "get_project",
            }

    if contains_any(q, [
        "who is joefel",
        "who is joefel lato",
        "about joefel",
        "tell me about joefel",
        "introduce joefel",
        "what does joefel do",
        "what is joefel",
    ]):
        identity = KNOWLEDGE["identity"]

        return {
            "message": (
                f'{identity["name"]} is a '
                f'{identity["role"]}. '
                f'{identity["summary"]}'
            ),
            "intent": "identity",
            "tool": "identity_lookup",
        }

    # Phase 3.0: verified skills tool
    if contains_any(q, [
        "skill",
        "skills",
        "technology",
        "technologies",
        "tech stack",
        "programming language",
        "what can he code",
        "what can joefel code",
    ]):
        skills = get_skills()

        return {
            "message": (
                "Joefel works with "
                + ", ".join(skills)
                + ". His main development focus includes responsive design, "
                  "UI development, e-commerce, AI and automation, and "
                  "full-stack web development."
            ),
            "intent": "skills_lookup",
            "tool": "get_skills",
        }

    # Phase 3.0: verified services tool
    if contains_any(q, [
        "service",
        "services",
        "what can he build",
        "what can joefel build",
        "what do you build",
        "what does he build",
        "website",
        "web application",
    ]):
        services = get_services()

        return {
            "message": (
                "Joefel can build "
                + ", ".join(services)
                + "."
            ),
            "intent": "services_lookup",
            "tool": "get_services",
        }

    # Phase 3.0: verified contact tool
    if contains_any(q, [
        "contact",
        "email",
        "hire",
        "reach joefel",
        "contact joefel",
        "work with joefel",
        "opportunity",
    ]):
        contact = get_contact()

        return {
            "message": (
                f'You can contact Joefel at '
                f'{contact["email"]}. '
                f'{contact["message"]}'
            ),
            "intent": "contact",
            "tool": "get_contact",
        }

    if contains_any_word(q, [
        "hello",
        "hi",
        "hey",
        "good morning",
        "good afternoon",
        "good evening",
    ]):
        return {
            "message": (
                "Hi! I'm Joefel AI. I can tell you about Joefel, "
                "his projects, skills, services, development process, "
                "and technical work."
            ),
            "intent": "greeting",
            "tool": "conversation",
        }

    # Phase 3.0: verified portfolio search fallback
    search_results = search_portfolio(q)

    if search_results:
        technology_matches = [
            item for item in search_results
            if item["type"] == "project_technology"
        ]

        if technology_matches:
            technology = technology_matches[0]["technology"]
            project_names = []
            seen = set()

            for item in technology_matches:
                if item["name"] not in seen:
                    project_names.append(item["name"])
                    seen.add(item["name"])

            return {
                "message": (
                    f"Projects using {technology}: "
                    + ", ".join(project_names)
                    + "."
                ),
                "intent": "technology_project_search",
                "tool": "search_portfolio",
            }

        result_names = ", ".join(item["name"] for item in search_results)

        return {
            "message": (
                f"I found this relevant portfolio information: "
                f"{result_names}."
            ),
            "intent": "portfolio_search",
            "tool": "search_portfolio",
        }

    # Phase 20-K-R22: Gemini free-tier general-purpose AI.
    # All verified portfolio routes above remain authoritative.
    gemini_result = answer_general_with_gemini(question, history)

    if gemini_result["available"]:
        return {
            "message": gemini_result["message"],
            "intent": gemini_result["intent"],
            "tool": gemini_result["tool"],
            "sources": gemini_result["sources"],
        }

    # Gemini is the sole general-purpose AI provider for this runtime.
    # If Gemini is unavailable, fail closed explicitly.

    # General-AI providers are unavailable in this runtime.
    # Do not pretend that the portfolio fallback answered a
    # general question. Keep provider state explicit.
    return {
        "message": (
            "I'm currently unable to reach my general AI service. "
            "I can still answer questions about Joefel, his projects, "
            "skills, services, and development work."
        ),
        "intent": "general_ai_unavailable",
        "tool": "general_ai",
        "sources": [],
    }


@app.route("/api/ai/health", methods=["GET"])
def health():
    return jsonify({
        "ok": True,
        "agent": "Joefel AI",
        "version": "3.0-web-connected",
        "status": "ready",
    })


@app.route("/api/ai/chat", methods=["OPTIONS"])
def chat_options():
    return ("", 204)


@app.route("/api/ai/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}

    message = data.get("message", "")
    history = data.get("history", [])

    if not isinstance(message, str):
        return jsonify({
            "ok": False,
            "error": "message must be a string",
        }), 400

    if not isinstance(history, list):
        history = []

    if len(message) > 2000:
        return jsonify({
            "ok": False,
            "error": "message is too long",
        }), 400

    result = agent(message, history)

    return jsonify({
        "ok": True,
        "agent": "Joefel AI",
        "version": "3.0-web-connected",
        "response": result["message"],
        "intent": result["intent"],
        "tool": result["tool"],
        "sources": result.get("sources", []),
    })


if __name__ == "__main__":
    import os

    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "8787")),
        debug=False,
    )
