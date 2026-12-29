"""Textos de la web. Cada texto visible es (español, inglés)."""
SITIO = "https://rochh3.github.io"
CORREO = "albert12082003@gmail.com"
GITHUB = "https://github.com/rochh3"
LINKEDIN = "https://www.linkedin.com/in/alberto-rocha-sanchez-1b16712b4"

# tipo: r = seguridad, g = aplicación, y = juego. ritmo: clase CSS de la luz. (x, y): sitio en la carta de 1600x1000.
PROYECTOS = [
    dict(id="collie", nombre="Collie", tipo="r", ritmo="fl2", senal="Fl(2) R 8s", x=748, y=318, ano="2026", img="collie_{l}",
         que=("Un sitio donde guardar lo que saben tus IAs, con revisión de seguridad antes de instalar nada.",
              "One place for everything your AIs know, with a security review before anything is installed."),
         como=("Una skill es código que tu IA ejecuta, así que Collie la escanea: instrucciones ocultas, ejecución remota y robo de credenciales. Su API local se defiende de CSRF y DNS rebinding. Node.js sin dependencias, servidor MCP propio y 51 tests.",
               "A skill is code your AI runs, so Collie scans it for hidden instructions, remote execution and credential theft. Its local API is hardened against CSRF and DNS rebinding. Dependency-free Node.js, its own MCP server and 51 tests."),
         tec="Node.js, MCP, CSP", repo="Collie"),
    dict(id="easycab", nombre="EasyCab", tipo="r", ritmo="fl3", senal="Fl(3) R 10s", x=640, y=452, ano="2024–25", img="easycab",
         que=("Una flota de taxis autónomos que sigue funcionando cuando algo se cae.",
              "A fleet of autonomous taxis that keeps running when something goes down."),
         como=("Cada taxi se autentica por TLS y habla con la central en AES-256-GCM, con clave propia y contador anti-replay. Si uno cae, su cliente pasa a otro taxi libre. Proyecto universitario de sistemas distribuidos.",
               "Each taxi authenticates over TLS and talks to the control centre in AES-256-GCM, with its own key and an anti-replay counter. If one fails, its customer moves to a free taxi. University project on distributed systems."),
         tec="Python, Kafka, FastAPI, Docker, TLS", repo="easycab"),
    dict(id="nitido", nombre="Nítido", tipo="g", ritmo="iso", senal="Iso G 4s", x=806, y=500, ano="2026", img="nitido",
         que=("Un técnico de IA para Windows que pide permiso antes de tocar nada.",
              "An AI technician for Windows that asks before touching anything."),
         como=("El agente mide el equipo por MCP, explica lo que encuentra y espera tu aprobación para cada cambio.",
               "The agent inspects the computer over MCP, explains what it finds and waits for your approval on every change."),
         tec="C#, .NET, MCP", repo="Nitido"),
    dict(id="roadtoc1", nombre="RoadToC1", tipo="g", ritmo="fl1", senal="Fl G 5s", x=700, y=622, ano="2026", img="roadtoc1",
         que=("La plataforma que me hice para preparar el C1 Advanced, que ya tengo.",
              "The platform I built to prepare for the C1 Advanced, which I now hold."),
         como=("Simula el examen, detecta dónde pierdes puntos y añade un tutor de IA que conoce tus errores. Más de 800 tests.",
               "It simulates the exam, shows where you lose marks and adds an AI tutor that knows your mistakes. More than 800 tests."),
         tec="TypeScript, React, Hono, SQLite", repo="RoadToC1"),
    dict(id="what-eat", nombre="what·eat", tipo="g", ritmo="oc", senal="Oc G 6s", x=560, y=572, ano="2026", img="whateat",
         que=("Decidir en grupo qué se cena, sin discutir.", "Deciding what a group eats, without the argument."),
         como=("Hasta ocho personas deslizan platos en tiempo real. El servidor tiene la última palabra y quien pierde la conexión vuelve a su sitio. 53 tests.",
               "Up to eight people swipe dishes in real time. The server has the final say, and anyone who drops out gets their seat back. 53 tests."),
         tec="Node.js, Socket.IO, PWA", repo="what-eat"),
    dict(id="sintonia", nombre="Sintonía", tipo="y", ritmo="fl2", senal="Fl(2) Y 8s", x=800, y=716, ano="2026", img="sintonia",
         que=("Un juego para dos: una pista, un espectro y a ver si pensáis igual.", "A game for two: one clue, one spectrum, and a test of whether you think alike."),
         como=("En un dispositivo o en dos, en tiempo real y con reconexión.", "On one device or two, in real time and with reconnection."),
         tec="Node.js, Socket.IO", repo="Wave-length"),
    dict(id="hundir-la-flota", nombre=("Hundir la flota", "Battleship"), tipo="y", ritmo="fl1", senal="Fl Y 5s", x=596, y=792, ano="2026", img="flota",
         que=("El clásico, multijugador y en el navegador.", "The classic, multiplayer and in the browser."),
         como=("Partidas en tiempo real para dos. El servidor gratuito tarda unos 30 segundos en despertar.", "Real-time matches for two. The free server takes about 30 seconds to wake up."),
         tec="Node.js, Express, Socket.IO", repo="Hundir_la_flota", web="https://hundir-la-flota.onrender.com"),
]
TFG = dict(x=476, y=676)

T = dict(
    lang=("es", "en"),
    titulo=("Alberto Rocha · Ciberseguridad y DevSecOps", "Alberto Rocha · Cybersecurity and DevSecOps"),
    desc=("Estudiante de último curso de Ingeniería Informática en Alicante. Auditorías web, DevSecOps y proyectos propios.",
          "Final-year Computer Engineering student in Alicante, Spain. Web security assessments, DevSecOps and personal projects."),
    saltar=("Saltar a los proyectos", "Skip to projects"),
    nav_p=("Proyectos", "Projects"), nav_e=("Experiencia", "Experience"), nav_c=("Contacto", "Contact"),
    otro=("English", "Español"), otro_l=("en", "es"),
    dia=("Ver de día", "Day view"), noche=("Ver de noche", "Night view"),
    lema=("Encuentro las rocas antes de que choque alguien.", "I find the rocks before someone hits them."),
    intro=("Me dedico a la ciberseguridad. He auditado aplicaciones web y APIs, y he automatizado la seguridad de sus despliegues. Termino Ingeniería Informática en la Universidad de Alicante y busco un puesto en remoto en <b>ciberseguridad, DevSecOps o cloud</b>.",
           "I work in cybersecurity. I have assessed web applications and APIs, and automated the security of their deployments. I am finishing a degree in Computer Engineering at the University of Alicante and looking for a remote role in <b>cybersecurity, DevSecOps or cloud</b>."),
    cv=("Descargar CV", "Download CV"),
    carta=("Carta de la bahía de Alicante. Cada luz es un proyecto.", "Chart of the Bay of Alicante. Each light is a project."),
    ley_r=("seguridad", "security"), ley_g=("aplicaciones", "applications"), ley_y=("juegos", "games"),
    proyectos=("Proyectos", "Projects"),
    proy_intro=("Los marinos usan un libro de faros para saber qué luz están viendo. Este es el mío.",
                "Sailors use a list of lights to know which one they are looking at. This is mine."),
    codigo=("Código", "Code"), jugar=("Jugar", "Play"),
    tfg_c=("TFG", "Thesis"),
    tfg_n=("Trabajo Fin de Grado", "Bachelor's thesis"), tfg_s=("en construcción", "under construction"),
    tfg=("Arquitectura distribuida edge-cloud para sistemas AIoT, segura y eficiente.", "A secure and efficient distributed edge-cloud architecture for AIoT systems."),
    exp=("Experiencia", "Experience"),
    her=("Con qué trabajo", "What I work with"),
    con=("¿Hablamos?", "Let's talk"),
    con_t=("Busco equipo en remoto, y estoy en Alicante. Escríbeme por correo o por LinkedIn.", "I am based in Alicante and looking for a remote team. Write to me by email or on LinkedIn."),
    pie=("Costa: © colaboradores de <a href=\"https://www.openstreetmap.org/copyright\">OpenStreetMap</a>. Las profundidades son inventadas: no la uses para navegar.",
         "Coastline: © <a href=\"https://www.openstreetmap.org/copyright\">OpenStreetMap</a> contributors. The depths are made up: do not use it for navigation."),
    fallo=("¿Has encontrado un fallo en esta web? <a href=\"/.well-known/security.txt\">Cuéntamelo</a>.", "Found a flaw in this site? <a href=\"/.well-known/security.txt\">Tell me</a>."),
)

EXPERIENCIA = [
    (("Sep – dic 2026", "Sep – Dec 2026"), ("Prácticas en ciberseguridad", "Cybersecurity intern"), "Levantina de Servicios en la Nube", [
        ("Auditorías de caja negra de aplicaciones web y APIs con Burp Suite.", "Black-box assessments of web applications and APIs with Burp Suite."),
        ("Informes de pentest y de retest, escritos en inglés.", "Pentest and retest reports, written in English."),
        ("Plantillas de GitHub Actions que analizan el código con Semgrep y las dependencias y contenedores con Trivy.", "GitHub Actions templates that scan code with Semgrep, and dependencies and containers with Trivy."),
        ("Una guía DevSecOps basada en Microsoft SDL y un plugin que comprueba la seguridad en cada commit.", "A DevSecOps guide based on Microsoft SDL and a plugin that checks security on every commit."),
    ]),
    (("2022 – 2027", "2022 – 2027"), ("Grado en Ingeniería Informática", "B.Sc. in Computer Engineering"), ("Universidad de Alicante", "University of Alicante"), [
        ("Último curso, itinerario de Tecnologías de la Información.", "Final year, Information Technology track."),
        ("Matrícula de Honor en Programación y en Bases de Datos.", "Highest honours in Programming and in Databases."),
    ]),
    (("2026", "2026"), ("Inglés C1 Advanced", "English C1 Advanced"), "Cambridge English", []),
    (("Además", "Also"), ("Hackathones y retos", "Hackathons and challenges"), ("INCIBE, Banco Sabadell y Universidad de Alicante", "INCIBE, Banco Sabadell and University of Alicante"), []),
    (("Además", "Also"), ("Desarrollo web freelance", "Freelance web development"), ("Webs para comercios locales", "Websites for local businesses"), []),
]
HERRAMIENTAS = [
    (("Seguridad", "Security"), ("Burp Suite, Semgrep, Trivy, SIEM, pruebas web y de APIs, informes", "Burp Suite, Semgrep, Trivy, SIEM, web and API testing, reporting")),
    (("DevSecOps y cloud", "DevSecOps and cloud"), ("GitHub Actions, runners propios, Docker, AWS", "GitHub Actions, self-hosted runners, Docker, AWS")),
    (("Sistemas y datos", "Systems and data"), ("Linux, Kafka, MySQL, Oracle", "Linux, Kafka, MySQL, Oracle")),
    (("Programación", "Programming"), ("Python, JavaScript, TypeScript, Java, C, C++, C#, SQL", "Python, JavaScript, TypeScript, Java, C, C++, C#, SQL")),
]
