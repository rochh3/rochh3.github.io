"""Textos de la web. Cada texto visible es (español, inglés)."""
SITIO = "https://rochh3.github.io"
CORREO = "albert12082003@gmail.com"
GITHUB = "https://github.com/rochh3"
LINKEDIN = "https://www.linkedin.com/in/alberto-rocha-sanchez-1b16712b4"

# tipo: r = seguridad, g = aplicación. ritmo: clase CSS de la luz. (x, y): sitio en la carta de 1600x1000.
PROYECTOS = [
    dict(id="collie", nombre="Collie", tipo="r", ritmo="fl2", senal="Fl(2) R 8s", x=748, y=318, ano="2026", img="collie_{l}",
         que=("Un hub visual para gestionar lo que saben tus IAs.",
              "A visual hub to manage what your AIs know."),
         como=("Reúne metodologías, conocimiento, skills y conectores MCP en una bóveda Markdown y los instala en Claude Code, Codex, Gemini CLI y Cursor. Antes revisa los riesgos: instrucciones ocultas, ejecución remota y robo de credenciales. Sin dependencias y con servidor MCP propio.",
               "It keeps methods, knowledge, skills and MCP connectors in a Markdown vault and installs them in Claude Code, Codex, Gemini CLI and Cursor. First it checks the risks: hidden instructions, remote execution and credential theft. No dependencies, and its own MCP server."),
         tec="Node.js, JavaScript, MCP, Markdown", repo="Collie"),
    dict(id="camigra", nombre="Camigra", tipo="r", ritmo="fl1", senal="Fl R 5s", x=735, y=180, ano="2026", img="camigra",
         que=("Cambia una web WordPress de servidor y comprueba que no se ha perdido nada.",
              "Moves a WordPress site to a new server and checks that nothing was lost."),
         como=("Sirve para cambiar de hosting sin ir a ciegas. Te guía paso a paso, copia los ficheros y la base de datos mientras la web sigue funcionando y, en el cambio final, trae las últimas novedades. Después compara cada fichero y cada tabla en los dos lados. Los servidores se emparejan con un código de un solo uso, hablan por TLS 1.3 mutuo y el de origen solo permite leer.",
               "It is for changing hosting without working blind. It guides you step by step, copies the files and the database while the site stays online and, at the final switch, brings over the latest changes. Then it compares every file and every table on both sides. The servers pair with a one-time code, talk over mutual TLS 1.3, and the source one only allows reading."),
         tec="Python, FastAPI, TLS, MariaDB, Docker", repo="Camigra"),
    dict(id="easycab", nombre="EasyCab", tipo="r", ritmo="fl3", senal="Fl(3) R 10s", x=640, y=452, ano="2024–25", img="easycab",
         que=("Simula en tiempo real cómo funcionaría una aplicación de taxis autónomos.",
              "Simulates in real time how an app for autonomous taxis would work."),
         como=("La ciudad y los taxis son ficticios; la arquitectura es la de un sistema real. Son microservicios distribuidos que se comunican por Kafka y atienden a muchos taxis y clientes a la vez. Si un taxi cae, su cliente pasa a otro libre, y al volver se autentica de nuevo y sigue donde estaba. Aplica seguridad de entornos reales: TLS, cifrado AES-256-GCM con una clave por taxi, protección anti-replay y auditoría. Proyecto universitario.",
               "The city and the taxis are fictional; the architecture is that of a real system. Distributed microservices communicate through Kafka and serve many taxis and customers at once. If a taxi goes down, its customer moves to a free one, and when it returns it authenticates again and picks up where it was. It applies real-world security: TLS, AES-256-GCM encryption with one key per taxi, anti-replay protection and an audit log. University project."),
         tec="Python, Kafka, FastAPI, Docker, TLS", repo="easycab"),
    dict(id="nitido", nombre="Nítido", tipo="g", ritmo="iso", senal="Iso G 4s", x=806, y=545, ano="2026", img="nitido",
         que=("Limpia, vigila y explica tu Windows, con una IA que no toca nada sin tu permiso.",
              "Cleans, watches and explains your Windows PC, with an AI that touches nothing without your permission."),
         como=("Libera espacio, controla qué arranca con el equipo y revisa Defender y los drivers. Le preguntas «¿qué está ocupando más espacio?» y el agente lo investiga con 25 herramientas propias. No tiene consola, las carpetas del sistema están protegidas y cada cambio espera a que lo apruebes.",
               "It frees up space, controls what starts with the computer and checks Defender and drivers. Ask “what is taking up the most space?” and the agent investigates with 25 purpose-built tools. It has no shell, system folders are protected and every change waits for your approval."),
         tec="C#, .NET Framework, WinForms, MCP", repo="Nitido"),
    dict(id="roadtoc1", nombre="RoadToC1", tipo="g", ritmo="fl1", senal="Fl G 5s", x=742, y=688, ano="2026", img="roadtoc1",
         que=("La plataforma que me hice para preparar el C1 Advanced, que ya tengo.",
              "The platform I built to prepare for the C1 Advanced, which I now hold."),
         como=("Simula el examen, detecta dónde pierdes puntos y añade un tutor de IA que conoce tus errores.",
               "It simulates the exam, shows where you lose marks and adds an AI tutor that knows your mistakes."),
         tec="TypeScript, React, Hono, SQLite", repo="RoadToC1"),
    dict(id="what-eat", nombre="what·eat", tipo="g", ritmo="oc", senal="Oc G 6s", x=590, y=596, ano="2026", img="whateat",
         que=("Decidir en grupo qué se cena, sin discutir.", "Deciding what a group eats, without the argument."),
         como=("Hasta ocho personas deslizan platos en tiempo real. El servidor tiene la última palabra y quien pierde la conexión vuelve a su sitio.",
               "Up to eight people swipe dishes in real time. The server has the final say, and anyone who drops out gets their seat back."),
         tec="Node.js, Socket.IO, PWA", repo="what-eat"),
]
TFG = dict(x=560, y=792)

T = dict(
    lang=("es", "en"),
    titulo=("Alberto Rocha · Ciberseguridad y DevSecOps", "Alberto Rocha · Cybersecurity and DevSecOps"),
    desc=("Estudiante de último curso de Ingeniería Informática en Alicante. Auditorías web, DevSecOps y proyectos propios.",
          "Final-year Computer Engineering student in Alicante, Spain. Web security assessments, DevSecOps and personal projects."),
    saltar=("Saltar a los proyectos", "Skip to projects"),
    nav_p=("Proyectos", "Projects"), nav_e=("Experiencia", "Experience"), nav_c=("Contacto", "Contact"),
    otro=("English", "Español"), otro_l=("en", "es"),
    dia=("Ver de día", "Day view"), noche=("Ver de noche", "Night view"),
    lema=("Ciberseguridad y DevSecOps", "Cybersecurity &amp; DevSecOps"),
    intro=("He auditado aplicaciones web y APIs, y he automatizado la seguridad de sus despliegues. Termino Ingeniería Informática en la Universidad de Alicante y busco un puesto en remoto en <b>ciberseguridad, DevSecOps o cloud</b>.",
           "I have assessed web applications and APIs, and automated the security of their deployments. I am finishing a degree in Computer Engineering at the University of Alicante and looking for a remote role in <b>cybersecurity, DevSecOps or cloud</b>."),
    cv=("Descargar CV", "Download CV"),
    carta=("Carta de la bahía de Alicante. Cada luz es un proyecto.", "Chart of the Bay of Alicante. Each light is a project."),
    ley_r=("seguridad", "security"), ley_g=("aplicaciones", "applications"),
    proyectos=("Proyectos", "Projects"),
    proy_intro=("Los marinos usan un libro de faros para saber qué luz están viendo. Este es el mío.",
                "Sailors use a list of lights to know which one they are looking at. This is mine."),
    codigo=("Código", "Code"),
    tfg_c=("TFG", "Thesis"),
    tfg_n=("Trabajo Fin de Grado", "Bachelor's thesis"), tfg_s=("en construcción", "under construction"),
    tfg=("Arquitectura distribuida edge-cloud para sistemas AIoT, segura y eficiente.", "A secure and efficient distributed edge-cloud architecture for AIoT systems."),
    exp=("Experiencia", "Experience"),
    her=("Con qué trabajo", "What I work with"),
    con=("Contacto", "Contact"),
    con_t=("Busco equipo en remoto, y estoy en Alicante. Escríbeme por correo o por LinkedIn.", "I am based in Alicante and looking for a remote team. Write to me by email or on LinkedIn."),
    pie=("Costa: © colaboradores de <a href=\"https://www.openstreetmap.org/copyright\">OpenStreetMap</a>. Las profundidades son inventadas: no la uses para navegar.",
         "Coastline: © <a href=\"https://www.openstreetmap.org/copyright\">OpenStreetMap</a> contributors. The depths are made up: do not use it for navigation."),
    fallo=("¿Has encontrado un fallo en esta web? <a href=\"mailto:albert12082003@gmail.com?subject=Fallo%20en%20rochh3.github.io\">Escríbeme</a>. También tengo <a href=\"/.well-known/security.txt\">security.txt</a>.", "Found a flaw in this site? <a href=\"mailto:albert12082003@gmail.com?subject=Flaw%20in%20rochh3.github.io\">Email me</a>. There is also a <a href=\"/.well-known/security.txt\">security.txt</a>."),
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
