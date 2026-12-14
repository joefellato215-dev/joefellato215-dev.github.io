(() => {

  "use strict";



  const KNOWLEDGE = window.JOEFEL_KNOWLEDGE;



  if (!KNOWLEDGE || typeof KNOWLEDGE !== "object") {

    console.error("Joefel AI: canonical knowledge failed to load.");

    return;

  }



  /*

   * Runtime compatibility map.

   *

   * Canonical knowledge intentionally stores projects as an array so the

   * portfolio has one clean source of project records. The existing chatbot

   * engine uses name-based lookup, so we derive that lookup map here.

   */

  const PROJECTS = Array.isArray(KNOWLEDGE.projects)

    ? Object.fromEntries(

        KNOWLEDGE.projects.map((project) => [project.name, project])

      )

    : KNOWLEDGE.projects;





  const API_URL =
    "https://joefel-portfolio-ai.onrender.com/api/ai/chat";

  const state = {
    messages: [],
    history: []
  };



  const $ = (selector) => document.querySelector(selector);



  const chat = $("#agentic-ai-chat");

  const input = $("#agentic-ai-input");

  const send = $("#agentic-ai-send");

  const prompts = document.querySelectorAll(".agentic-ai-prompt");

  const clear = $("#agentic-ai-clear");

  const status = $("#agentic-ai-status");



  if (!chat || !input || !send) return;



  const escapeHTML = (value) =>

    String(value)

      .replace(/&/g, "&amp;")

      .replace(/</g, "&lt;")

      .replace(/>/g, "&gt;")

      .replace(/"/g, "&quot;")

      .replace(/'/g, "&#039;");



  const timeNow = () =>

    new Intl.DateTimeFormat([], {

      hour: "numeric",

      minute: "2-digit"

    }).format(new Date());



  function scrollChat() {

    chat.scrollTo({

      top: chat.scrollHeight,

      behavior: "smooth"

    });

  }



  function addMessage(role, text, actions = []) {

    const message = document.createElement("article");

    message.className = `agentic-message agentic-message-${role}`;



    const label = role === "assistant" ? "Joefel AI" : "You";



    message.innerHTML = `

      <div class="agentic-message-meta">

        <span>${escapeHTML(label)}</span>

        <time>${escapeHTML(timeNow())}</time>

      </div>

      <div class="agentic-message-bubble">

        ${escapeHTML(text).replace(/\n/g, "<br>")}

      </div>

      ${

        actions.length

          ? `<div class="agentic-message-actions">

              ${actions

                .map(

                  (action) =>

                    `<button type="button"

                      class="agentic-action"

                      data-action="${escapeHTML(action.action)}">

                      ${escapeHTML(action.label)}

                    </button>`

                )

                .join("")}

            </div>`

          : ""

      }

    `;



    chat.appendChild(message);

    state.messages.push({ role, text });

    scrollChat();

  }



  function showTyping() {

    const typing = document.createElement("div");

    typing.id = "agentic-ai-typing";

    typing.className = "agentic-typing";

    typing.innerHTML = `

      <span></span><span></span><span></span>

      <em>Joefel AI is thinking</em>

    `;

    chat.appendChild(typing);

    scrollChat();

  }



  function hideTyping() {

    $("#agentic-ai-typing")?.remove();

  }



  function projectActions(name) {

    return [

      {

        label: `View ${name}`,

        action: `project:${name}`

      },

      {

        label: "View all projects",

        action: "projects"

      }

    ];

  }



  function answerProject(name) {

    const project = PROJECTS[name];



    if (!project) {

      return {

        text:

          "I don't have detailed information about that project in Joefel's current portfolio knowledge.",

        actions: [{ label: "View Projects", action: "projects" }]

      };

    }



    const highlights = Array.isArray(project.highlights)

      ? project.highlights

      : [];



    const projectType = {

      "E-Commerce / Full Stack": "a full-stack e-commerce project",

      "Business Website": "a business website",

      "AI Project": "an AI project"

    }[project.type] ||

      `${/^[aeiou]/i.test(project.type) ? "an" : "a"} ${project.type}`;



    return {

      text:

        `${name} is ${projectType}.\n\n` +

        `Status: ${project.status}\n\n` +

        `${project.description}\n\n` +

        `Technologies: ${project.technologies.join(" • ")}\n\n` +

        (

          highlights.length

            ? `Key areas: ${highlights.join(" • ")}`

            : ""

        ),

      actions: projectActions(name)

    };

  }



  function answerSkills() {

    return {

      text:

        "Joefel's strongest technical areas are web development, responsive interface work, full-stack development, e-commerce, and AI-assisted tools.\n\n" +

        `On the frontend, he works with ${KNOWLEDGE.skills.frontend.join(", ")}.\n\n` +

        `On the backend, he uses ${KNOWLEDGE.skills.backend.join(", ")}.\n\n` +

        `For data and development tools, he works with ${KNOWLEDGE.skills.database.join(", ")} and ${KNOWLEDGE.skills.tools.join(", ")}.\n\n` +

        `His current development focus includes ${KNOWLEDGE.skills.developmentFocus.join(", ")}.`,

      actions: [

        { label: "View Projects", action: "projects" },

        { label: "View Services", action: "services" },

        { label: "Contact Joefel", action: "contact" }

      ]

    };

  }



  function answerServices() {

    return {

      text:

        "Joefel offers practical development services focused on useful, responsive digital products.\n\n" +

        KNOWLEDGE.services

          .map(

            (service) =>

              `• ${service.name}: ${service.description}`

          )

          .join("\n\n"),

      actions: [

        { label: "View Projects", action: "projects" },

        { label: "What Can He Build?", action: "capabilities" },

        { label: "Contact Joefel", action: "contact" }

      ]

    };

  }



  function answerCapabilities() {

    return {

      text:

        "Joefel can build and work on:\n\n" +

        KNOWLEDGE.capabilities.map((item) => `• ${item}`).join("\n") +

        "\n\nHis work combines practical web development, responsive interfaces, full-stack applications, e-commerce, AI, and automation.",

      actions: [

        { label: "View Services", action: "services" },

        { label: "View Projects", action: "projects" },

        { label: "View Skills", action: "skills" }

      ]

    };

  }



  function answerAIWork() {

    const oculus = PROJECTS["Oculus AI"];



    if (!oculus) {

      return {

        text:

          "Joefel's AI work focuses on practical tools that can assist with automation, intelligent interactions, and useful digital experiences. He is particularly interested in exploring how AI can become part of real web applications rather than existing only as a standalone concept.",

        actions: [

          { label: "View Capabilities", action: "capabilities" },

          { label: "View Skills", action: "skills" }

        ]

      };

    }



    const highlights = Array.isArray(oculus.highlights)

      ? oculus.highlights

      : [];



    const aiAreas = highlights.filter((item) =>

      /AI assistant|voice interaction|automation|intelligent tools|web-based control/i.test(

        item

      )

    );



    return {

      text:

        "Joefel's AI work focuses on making intelligent tools practical and useful in real digital products.\n\n" +

        `${oculus.name} is his current AI project. ${oculus.description.charAt(0).toUpperCase()}${oculus.description.slice(1)}\n\n` +

        (

          aiAreas.length

            ? `The project explores ${aiAreas.join(", ")}.\n\n`

            : ""

        ) +

        `The current technology stack includes ${oculus.technologies.join(", ")}.`,

      actions: [

        { label: "View Oculus AI", action: "project:Oculus AI" },

        { label: "View Capabilities", action: "capabilities" },

        { label: "View Skills", action: "skills" }

      ]

    };

  }



  function answerWorkflow() {

    return {

      text:

        "Joefel approaches development as a practical process rather than simply writing code as quickly as possible. He focuses on understanding the goal first, planning the solution, building it carefully, and then improving it through testing and refinement.\n\n" +

        KNOWLEDGE.workflow.map((item, index) => `${index + 1}. ${item}`).join("\n") +

        "\n\nThe goal is to create something that is useful, responsive, maintainable, and appropriate for the people who will actually use it.",

      actions: [

        { label: "View Services", action: "services" },

        { label: "View Projects", action: "projects" },

        { label: "Contact Joefel", action: "contact" }

      ]

    };

  }



  function answerAbout() {

    return {

      text:

        `${KNOWLEDGE.profile.name} is a ${KNOWLEDGE.profile.title} based in ${KNOWLEDGE.profile.location}.\n\n` +

        KNOWLEDGE.profile.summary +

        "\n\nHis work is centered on building practical digital experiences—from responsive websites and e-commerce platforms to full-stack applications and AI-powered tools.",

      actions: [

        { label: "View Skills", action: "skills" },

        { label: "View Projects", action: "projects" },

        { label: "How I Work", action: "workflow" }

      ]

    };

  }



  function answerEducation() {

    return {

      text:

        `Program: ${KNOWLEDGE.education.program}\n` +

        `Institution: ${KNOWLEDGE.education.institution}\n` +

        `Status: ${KNOWLEDGE.education.status}\n` +

        `Degree status: ${KNOWLEDGE.education.degreeStatus}`,

      actions: [

        { label: "View Skills", action: "skills" },

        { label: "Contact Joefel", action: "contact" }

      ]

    };

  }



  function answerPhilosophy() {

    return {

      text:

        "Joefel's personal philosophy is about choosing purpose and direction rather than simply accepting circumstances.\n\n" +

        KNOWLEDGE.philosophy,

      actions: [

        { label: "About Joefel", action: "about" },

        { label: "How I Work", action: "workflow" }

      ]

    };

  }



  function answerCivicPerspective() {

    const perspective = Array.isArray(KNOWLEDGE.civicPerspective)

      ? KNOWLEDGE.civicPerspective

      : [];



    return {

      text:

        "Joefel's civic perspective emphasizes thoughtful citizenship, accountability, critical thinking, and responsible leadership.\n\n" +

        perspective.map((item) => `• ${item}`).join("\n"),

      actions: [

        { label: "Personal Philosophy", action: "philosophy" },

        { label: "About Joefel", action: "about" }

      ]

    };

  }



  function answerContact() {

    return {

      text:

        `You can contact Joefel through:\n\n` +

        `Email: ${KNOWLEDGE.contact.email}\n` +

        `Phone: ${KNOWLEDGE.contact.phone}\n` +

        `Location: ${KNOWLEDGE.contact.location}`,

      actions: [

        { label: "Email Joefel", action: "email" },

        { label: "View Resume", action: "resume" }

      ]

    };

  }



  function answerProjects() {

    const names = Object.keys(PROJECTS);



    return {

      text:

        "Joefel's current portfolio includes several projects covering e-commerce, business websites, AI, and responsive web development.\n\n" +

        names.map((name) => `• ${name}`).join("\n") +

        "\n\nIf you want, I can explain what any of these projects does, its current status, and the technologies involved.",

      actions: names.map((name) => ({

        label: name,

        action: `project:${name}`

      }))

    };

  }



  function generateAnswer(question) {

    const q = question.toLowerCase().trim();



    if (!q) {

      return {

        text: "Ask me something about Joefel's projects, skills, experience, education, or technical work."

      };

    }



    /*

     * Intent routing order:

     * 1. Greeting

     * 2. Explicit project names

     * 3. Capability / service / workflow questions

     * 4. Technical / profile topics

     * 5. Generic project discovery

     * 6. Fallback

     */



    if (

      /^hello[!,. ]*$|^hi[!,. ]*$|^hey[!,. ]*$|good morning|good afternoon|good evening/.test(

        q

      )

    ) {

      return {

        text:

          "Hello! I'm Joefel AI, the portfolio assistant. Ask me about Joefel's projects, technologies, education, or the kind of web applications he builds.",

        actions: [

          { label: "Explore Projects", action: "projects" },

          { label: "View Technologies", action: "skills" }

        ]

      };

    }



    /*
     * Explicit navigation to Beyond Code / Books.
     *
     * Supports normal navigation phrases plus small typo tolerance:
     * beyond code, beyondcode, beyond cod, boyend code, books section.
     */
    if (
      /(?:open|show|go to|take me to|navigate to|bring me to|jump to|view)\s+(?:the\s+)?(?:beyond\s*code|boyend\s*code|books?\s+section)/.test(
        q
      ) ||
      /(?:beyond\s*code|boyend\s*code|beyond\s+cod|books?\s+section)/.test(
        q
      )
    ) {
      return {
        text: "Opening Beyond Code.",
        actions: [
          { label: "Open Beyond Code", action: "books" }
        ]
      };
    }


    if (

      /prometheus|prometheus market|market|ecommerce|e-commerce|inventory|order management/.test(

        q

      )

    ) {

      return answerProject("Prometheus Market");

    }



    if (/miguel|miguel lechon|lechon/.test(q)) {

      return answerProject("Miguel Lechon");

    }



    if (

      /oculus|oculus ai|ai assistant project|voice interaction/.test(q)

    ) {

      return answerProject("Oculus AI");

    }



    if (

      /portfolio project|personal portfolio|my portfolio|joefel's portfolio|joefel portfolio/.test(

        q

      )

    ) {

      return answerProject("Personal Portfolio");

    }



    if (

      /(?:tell me about|talk about|explain|what is|what's|what does .* do|what .* do with).*(?:his|joefel'?s)? ?(?:ai|artificial intelligence)/.test(

        q

      ) ||

      /(?:ai|artificial intelligence).*(?:work|projects?|assistant work|automation|does he do|is he working on)/.test(

        q

      ) ||

      /(?:work|projects?|assistant work|automation).*(?:ai|artificial intelligence)/.test(

        q

      ) ||

      /intelligent tools|voice interaction/.test(q)

    ) {

      return answerAIWork();
    }

    /*
     * 3. Explicit navigation to Joefel AI
     */

    if (
      /(?:open|show|go to|take me to|navigate to|bring me to|jump to|view).*(?:joefel\s*)?(?:ai|artificial intelligence)(?:\s+section)?/.test(
        q
      ) ||
      /(?:joefel\s*)?(?:ai|artificial intelligence)(?:\s+section)?\s+(?:open|show|go to)/.test(
        q
      )
    ) {
      return {
        text: "Opening Joefel AI.",
        actions: [
          { label: "Open Joefel AI", action: "ai" }
        ]
      };
    }



    if (

      /what can .*build|what does .*build|what can .*make|what kind of .*build|what kind of .*website|what kind of .*websites|what kind of .*application|what kind of .*applications|what can .*do|capabilit|can .*build|can .*make/.test(

        q

      )

    ) {

      return answerCapabilities();

    }



    if (

      /civic|citizenship|leadership|democracy|public servants|public service|voting|vote thoughtfully|critical thinking|unity|national perspective/.test(

        q

      )

    ) {

      return answerCivicPerspective();

    }



  if (

      /philosophy|personal philosophy|what does .*believe|what does .*stand for|what is .*belief|what are .*beliefs|life philosophy|personal values|what guides .*work|what guides .*life/.test(

        q

      )

    ) {

      return answerPhilosophy();

    }







    if (

      /service|services|what does .*offer|what does .*provide|what services|web development service|e-commerce service|ui development service|ai and automation service/.test(

        q

      )

    ) {

      return answerServices();

    }



    if (

      /workflow|process|how does .*work|how does .*develop|how does .*build|development process|development approach|working process|approach to development|what is .*approach/.test(

        q

      )

    ) {

      return answerWorkflow();

    }



    if (

      /skill|technology|technologies|stack|programming language|technical skill|tech stack|what technology|what technologies|what tools|what does .*use|what is he good at|what is joefel good at|what are his strengths|what are joefel'?s strengths|what does he know/.test(

        q

      )

    ) {

      return answerSkills();

    }



    if (

      /who is joefel|who is he|about joefel|about him|tell me about joefel|tell me about him|introduce joefel|introduce him|what does joefel do|what does he do|what kind of developer|what type of developer|what sort of developer/.test(

        q

      )

    ) {

      return answerAbout();

    }



    if (

      /education|school|college|degree|study|studied|where did .*study|where did .*go to school|what did .*study|what is .*studying|what course|what program|university|institution/.test(

        q

      )

    ) {

      return answerEducation();

    }



    if (

      /contact|email|phone|hire|reach|message|get in touch|how can i contact/.test(

        q

      )

    ) {

      return answerContact();

    }



    if (

      /project|projects|built|created|developed|work|portfolio work|what has he built|what has joefel built|what has he created|what has joefel created|tell me about his work|tell me about joefel'?s work|what work has he done/.test(

        q

      )

    ) {

      return answerProjects();

    }



    return {

      text:

        "I can help you explore Joefel's portfolio. Try asking about his projects, technologies, education, or what he can build.",

      actions: [

        { label: "Explore Projects", action: "projects" },

        { label: "View Technologies", action: "skills" },

        { label: "Contact Joefel", action: "contact" }

      ]

    };

  }





  function executeAction(action) {

    const answerAction = (result) => {

      if (!result || !result.text) {

        return;

      }



      addMessage("assistant", result.text, result.actions || []);

      speakAnswer(result.text);

    };



    if (action === "ai") {
      const section = document.querySelector("#agentic-ai");

      section?.scrollIntoView({
        behavior: "smooth",
        block: "start"
      });

      window.setTimeout(() => {
        document.querySelector("#agentic-ai-input")?.focus();
      }, 500);

      return;
    }

    if (action === "books") {

      const section = document.querySelector("#books");

      section?.scrollIntoView({
        behavior: "smooth",
        block: "start"
      });

      window.setTimeout(() => {
        document.querySelector("#agentic-ai-input")?.focus();
      }, 500);

      return;

    }


    if (action === "projects") {

      const section = document.querySelector("#projects");

      section?.scrollIntoView({ behavior: "smooth" });

      return;

    }



    if (action === "skills") {

      const section = document.querySelector("#skills");

      section?.scrollIntoView({ behavior: "smooth" });

      return;

    }



    if (action === "contact") {

      const section = document.querySelector("#contact");

      section?.scrollIntoView({ behavior: "smooth" });

      return;

    }



    if (action === "about") {

      answerAction(answerAbout());

      return;

    }



    if (action === "workflow") {

      answerAction(answerWorkflow());

      return;

    }



    if (action === "philosophy") {

      answerAction(answerPhilosophy());

      return;

    }



    if (action === "civic") {

      answerAction(answerCivicPerspective());

      return;

    }



    if (action === "services") {

      answerAction(answerServices());

      return;

    }



    if (action === "capabilities") {

      answerAction(answerCapabilities());

      return;

    }



    if (action === "resume") {

      window.location.href = "resume/";

      return;

    }



    if (action === "email") {

      window.location.href =

        `mailto:${KNOWLEDGE.contact.email}?subject=Portfolio%20Inquiry`;

      return;

    }



    if (action.startsWith("project:")) {

      const name = action.slice("project:".length);



      const project = Object.keys(PROJECTS).find(

        (projectName) => projectName === name

      );



      if (project) {

        addMessage("user", `Tell me about ${project}.`);

        showTyping();



        window.setTimeout(() => {

          hideTyping();

          const result = answerProject(project);

          addMessage("assistant", result.text, result.actions || []);

          speakAnswer(result.text);

        }, 450);

      }

    }

  }



  async function ask(question) {
    const text = question.trim();

    if (!text || send.disabled) return;

    if ("speechSynthesis" in window) {
      window.speechSynthesis.cancel();
    }

    if (status) {
      status.textContent = "Thinking...";
    }

    input.value = "";
    send.disabled = true;

    addMessage("user", text);
    showTyping();

    try {
      const response = await fetch(API_URL, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          message: text,
          history: state.history.slice(-6)
        })
      });

      if (!response.ok) {
        throw new Error(
          "AI backend returned HTTP " + response.status
        );
      }

      const data = await response.json();

      if (!data.ok || !data.response) {
        throw new Error("Invalid AI backend response.");
      }

      const answer = String(data.response).trim();

      state.history.push({
        role: "user",
        content: text
      });

      state.history.push({
        role: "assistant",
        content: answer
      });

      hideTyping();

      addMessage("assistant", answer);
      speakAnswer(answer);

      if (status) {
        status.textContent =
          data.intent === "web_research"
            ? "Web-connected"
            : "Ready";
      }

      if (typeof gtag === "function") {
        gtag("event", "ai_message_sent", {
          event_category: "engagement",
          event_label: "Joefel AI"
        });
      }
    } catch (error) {
      console.error("Joefel AI error:", error);

      hideTyping();

      addMessage(
        "assistant",
        "I couldn't connect to the portfolio AI backend right now. Please try again in a moment."
      );

      if (status) {
        status.textContent = "Connection unavailable";
      }
    } finally {
      send.disabled = false;
      input.focus();
    }
  }

  const form = $("#agentic-ai-form");

  const voiceButton = $("#agentic-ai-voice");
  const voiceLabel = $("#agentic-ai-voice-label");

  let voiceEnabled = true;

  const isFacebookBrowser = () =>
    /FBAN|FBAV|FB_IAB|FB4A|FBIOS/i.test(
      navigator.userAgent || ""
    );

  const updateVoiceControl = () => {
    if (!voiceButton || !voiceLabel) {
      return;
    }

    voiceButton.setAttribute("aria-pressed", String(voiceEnabled));

    const facebookBrowser = isFacebookBrowser();

    voiceButton.setAttribute(
      "aria-label",
      facebookBrowser
        ? "Voice works best in Chrome"
        : voiceEnabled
          ? "Turn voice output off"
          : "Turn voice output on"
    );

    voiceLabel.textContent = facebookBrowser
      ? "Voice: Chrome recommended"
      : voiceEnabled
        ? "Voice On"
        : "Voice Off";
  };

  const speakAnswer = (text) => {
    if (!voiceEnabled) {
      return;
    }

    if (isFacebookBrowser()) {
      if (status) {
        status.textContent =
          "Voice works best in Chrome. Open this portfolio in Chrome for spoken answers.";
      }

      return;
    }

    if (!("speechSynthesis" in window) ||
        typeof window.SpeechSynthesisUtterance !== "function") {
      if (status) {
        status.textContent = "Voice unavailable";
      }
      return;
    }

    const spokenText = String(text || "").trim();

    if (!spokenText) {
      return;
    }

    const synth = window.speechSynthesis;

    synth.cancel();

    try {
      synth.resume();
    } catch (error) {
      console.warn("Joefel AI: speech resume failed.", error);
    }

    const speak = () => {
      const utterance = new SpeechSynthesisUtterance(spokenText);

      /*
       * Soft female assistant presentation.
       *
       * Android/Chrome exposes a generic English United States
       * voice on this device, so use that voice explicitly and
       * keep the delivery slightly slower with a gentle pitch.
       */
      utterance.lang = "en-US";
      utterance.rate = 0.92;
      utterance.pitch = 1.08;
      utterance.volume = 1;

      const voices = synth.getVoices();

      /*
       * Use the English United States voice exposed by Android/Chrome.
       * The device provides the actual voice characteristics; the
       * assistant presentation is tuned above for a soft female style.
       */
      const preferredVoice =
        voices.find((voice) =>
          /^en-US$/i.test(voice.lang) &&
          /English United States/i.test(voice.name)
        ) ||
        voices.find((voice) => /^en-US$/i.test(voice.lang)) ||
        voices.find((voice) => /^en-/i.test(voice.lang)) ||
        voices.find((voice) => /English/i.test(voice.name));

      if (preferredVoice) {
        utterance.voice = preferredVoice;
      }

      utterance.onstart = () => {
        if (status) {
          status.textContent = "Speaking…";
        }
      };

      utterance.onend = () => {
        if (status) {
          status.textContent = "Ready";
        }
      };

      utterance.onerror = (event) => {
        console.warn("Joefel AI speech error:", event);

        if (status) {
          status.textContent = "Voice unavailable";
        }
      };

      try {
        synth.resume();
        synth.speak(utterance);
      } catch (error) {
        console.error("Joefel AI speech failed:", error);

        if (status) {
          status.textContent = "Voice unavailable";
        }
      }
    };

    const voices = synth.getVoices();

    if (voices.length) {
      speak();
      return;
    }

    let handled = false;

    const handleVoicesChanged = () => {
      if (handled) {
        return;
      }

      handled = true;
      synth.removeEventListener("voiceschanged", handleVoicesChanged);
      speak();
    };

    synth.addEventListener("voiceschanged", handleVoicesChanged);

    window.setTimeout(() => {
      if (handled) {
        return;
      }

      handled = true;
      synth.removeEventListener("voiceschanged", handleVoicesChanged);
      speak();
    }, 1000);
  };



  voiceButton?.addEventListener("click", () => {
    voiceEnabled = !voiceEnabled;

    if (!voiceEnabled && "speechSynthesis" in window) {
      window.speechSynthesis.cancel();

      if (status) {
        status.textContent = "Voice Off";
      }
    } else if (status) {
      status.textContent = "Ready";
    }

    updateVoiceControl();
  });

  updateVoiceControl();

  if (isFacebookBrowser() && status) {
    status.textContent =
      "Voice works best in Chrome. Open this portfolio in Chrome for spoken answers.";
  }


  form?.addEventListener("submit", (event) => {

    event.preventDefault();

    ask(input.value);

  });



  prompts.forEach((button) => {

    button.addEventListener("click", () => {

      ask(button.dataset.prompt || button.textContent);

    });

  });



  chat.addEventListener("click", (event) => {

    const button = event.target.closest("[data-action]");

    if (!button) return;



    executeAction(button.dataset.action);

  });



  clear?.addEventListener("click", () => {

    if ("speechSynthesis" in window) {

      window.speechSynthesis.cancel();

    }



    if (status) {

      status.textContent = "Ready";

    }



    chat.innerHTML = "";

    state.messages = [];

    addMessage(

      "assistant",

      "Conversation cleared. What would you like to know about Joefel?",

      [

        { label: "Explore Projects", action: "projects" },

        { label: "View Technologies", action: "skills" }

      ]

    );

  });



  if (status) {

    status.textContent = "Ready";

  }



  addMessage(

    "assistant",

    "Hi! I'm Joefel's portfolio AI assistant. Ask me about his projects, technologies, education, or what he can build.",

    [

      { label: "Explore Projects", action: "projects" },

      { label: "View Technologies", action: "skills" }

    ]

  );

})();
