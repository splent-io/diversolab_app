"""Product-owned seed content for diversolab_app.

Features seed what every product of the line shares; what this website says
about itself lives here. The AboutSeeder below replaces the (empty) seeder of
splent_feature_about, the TeamSeeder the sample one of splent_feature_team,
and the ToolsSeeder the sample one of splent_feature_tools; their images ship
in seed_media/ next to this file.

Content migrated from diversolab.us.es: the "About Us" page plus the homepage
intro blurb, and the "Our values" page (English version), with the Elementor
markup cleaned down to semantic HTML.
"""

import os

from splent_framework.seeders.BaseSeeder import BaseSeeder

from splent_framework.db import db
from splent_framework.utils.text import slugify

from splent_io.splent_feature_about.models import AboutSection
from splent_io.splent_feature_team.models import Role, TeamMember
from splent_io.splent_feature_tools.models import Tool

try:
    from splent_io.splent_feature_media.services import MediaService
except ImportError:
    MediaService = None


def _seed_image(filename, title=""):
    """Import a bundled photo through the media feature and return its URL."""
    if MediaService is None:
        return ""
    path = os.path.join(os.path.dirname(__file__), "seed_media", filename)
    # Same source keys the feature seeder used, so a database seeded before
    # this content moved into the product does not reimport the photos.
    item = MediaService().import_from_file(
        path, title=title, source_key="seed://about/" + filename
    )
    return item.url


# Photos shown between the two subsections, in order.
WHO_WE_ARE_IMAGES = [
    ("university-of-seville.jpg", "University of Seville"),
    (
        "computer-engineering-school-seville.jpg",
        "School of Computer Engineering, University of Seville",
    ),
]

WHO_WE_ARE = """\
<p>We specialize in variability-intensive systems, focusing on all aspects of
variability. We have pioneered automated analysis techniques globally to
address these systems, as well as systems and software product lines. Our
expertise spans cybersecurity, data visualization, video encoding, mobile
computing, web development, FLOSS management, DevOps, software testing,
software evolution, and software architecture, among other areas.</p>

<h3>Historical background</h3>
<p>The Diverso Lab was initiated in 2012 with the starting of Jose A.
Galindo's PhD thesis advised by David Benavides. In that time, Jose A. had
difficulties to study a PhD thesis in Sevilla and we found a Talentia
competitive scholarship, so he did his PhD in a co-tutelle programme with
Virginia Tech, INRIA Rennes and University of Seville involved. In
perspective, this was the birth of the DiversoLab. We have always had an
international and collaborative perspective. We belong to the
<a href="https://i3us.us.es/">I3US institute on informatics</a>.</p>

{images}

<h3>Research fields</h3>
<p>We are specialized in variability-intensive systems. Everything that has
variability is of our interest. We have pioneered worldwide automated
analysis techniques to deal with variability-intensive systems and systems
and software product lines. Some of the areas where we applied those
techniques are Artificial Intelligence, Cybersecurity, Health, Agriculture,
Education, Computational Thinking, Data Visualization, Video Encoding,
Mobile Computing, Web Development, FLOSS management, DevOps, Software
Testing, Software Evolution and Software Architecture, among many others.</p>
"""

OUR_VALUES = """\
<p>At Diverso Lab our motto is "international computing", an expression that
reflects our international and collaborative calling in science and
innovation. But that global outlook always stems from a clear commitment, to
work for our land and contribute to the progress and wellbeing of
Andalusia.</p>

<p>From our research group at the University of Seville, one of our core
values is to advance knowledge in software engineering, artificial
intelligence, and computer systems in general, strategic fields for the
technological, social, and economic development of the community closest to
us. In a context like the present one, shaped in 2025 and 2026 by the
consolidation of generative artificial intelligence, the new European AI
regulation, and the push toward digital technological sovereignty, our role
as active agents of innovation is highly relevant.</p>

<p>Andalusia is living through a pivotal moment in its digital
transformation. Technology is no longer merely a support, but an essential
infrastructure for competitiveness and social cohesion. In this scenario, we
work on developing high-quality, innovative software and on implementing
intelligent systems that optimize processes in sectors such as health,
education, industry, public administration, and agriculture. The responsible
integration of emerging technologies, such as artificial intelligence, the
Internet of Things, and data-based systems, is part of our day-to-day work,
always from an ethical, critical, sustainable, and people-centered
perspective.</p>

<p>Our research seeks not only to solve technical challenges, but to
contribute to an Andalusia that is fairer, more inclusive, sustainable,
equal, and prepared for global challenges. We believe that the digital
future is built with local talent, international cooperation, and a genuine
commitment to what is close to home.</p>

<p>We believe in the common good and in solidarity, as we see it as a more
efficient and productive way of building for the long term, and that is why
we define a series of values, which are the following.</p>

<ul>
<li>Excellence, understood as rigor and continuous improvement. We shy away
from elitist, exclusionary, or sectarian declarations of excellence. We
believe in work done well, with effort, rigor, self-criticism, and
continuous improvement. We recognize all the talent around us and, although
we are aware of the economic and social constraints of our environment, we
want to help change it through quality.</li>
<li>Solidarity. We set ourselves the goal of dedicating 0.7% of our budget
to development aid, solidarity, and cooperation. We believe in solidarity
outward but also inward. We prefer cooperation to competition.</li>
<li>Equality as a pillar of our action. Equality from many perspectives,
including the promotion and participation of women and men on equal terms,
striving to bring female talent into a male-dominated profession such as
computer engineering.</li>
<li>Sustainability as an element of climate and environmental awareness. We
are aware of the planet's limits and strive to promote sustainable projects
with an eco-logical conscience.</li>
<li>Technological sovereignty as a structuring element of balanced powers in
the management of information and technology. Wherever we can, we commit to
free, decentralized, and collaborative systems.</li>
<li>Defense of the public services system, with special attention to public
health and education. We believe that everyone has the right to quality
public services, and to that end we work to strengthen the public services
network, with special attention to health and education. We believe that
resources and projects should be devoted to strengthening collaboration with
public service entities, with particular emphasis on the public health and
education systems.</li>
<li>Defense of peace and non-violence. We believe that the best way to
resolve conflicts is through peace, dialogue, and non-violence. We believe
that resources and projects should be devoted to projects of peace and
progress, prioritizing other types of projects over defense or military
ones.</li>
<li>A secular education and research that, while respecting individual
beliefs, is entirely independent of any religious doctrine. It is grounded
strictly in reason, critical thinking, and scientific knowledge,
safeguarding freedom of conscience, tolerance, and respect for diversity
without imposing dogmas.</li>
<li>A transparent mode of operation, in which group members and even
outsiders can know our values and our decision-making process. With
traceable decisions and identifiable people responsible for them.</li>
<li>A collaborative and ethical decision-making system. Collaborative, in
which decision-making power is shared and reached by consensus. We believe
that more collaborative decisions are generally better.</li>
<li>An international vision of education and research that is compatible
with recognizing and valuing the local as well, one that is curious about
what is diverse, tolerant of differences, and marked by a multicultural
outlook.</li>
<li>We value collaboration with industry as an opportunity to transfer
knowledge from the university to society, and vice versa, but collaborations
with private companies must guarantee that the group can publish results
openly or reuse them for other research.</li>
<li>We believe in open science, so we give priority to projects,
conferences, journals, and initiatives in which we can publish our results,
tools, and datasets under free licenses that allow their reuse by society
and reproducibility by the research community.</li>
<li>We believe our work is complete when the results genuinely reach
society. Therefore, we are not satisfied with merely publishing an article;
afterward we organize outreach, dissemination, and transfer activities to
bring the results of our work to the people, communities, and institutions
involved.</li>
<li>We prioritize the physical and mental health of our team members, and of
our collaborators, above any of the objectives listed above.</li>
</ul>
"""


def _who_we_are_images_html():
    tags = []
    for filename, alt in WHO_WE_ARE_IMAGES:
        url = _seed_image(filename, title=alt)
        if url:
            tags.append(f'<img src="{url}" alt="{alt}">')
    if not tags:
        return ""
    return '<div class="about-gallery">\n' + "\n".join(tags) + "\n</div>"


class AboutSeeder(BaseSeeder):
    replaces = ("splent_io.splent_feature_about",)

    def run(self):
        self.seed(
            [
                AboutSection(
                    slug="who-we-are",
                    title="Who we are",
                    content=WHO_WE_ARE.format(images=_who_we_are_images_html()).strip(),
                    order=1,
                    published=True,
                ),
                AboutSection(
                    slug="our-values",
                    title="Our values",
                    content=OUR_VALUES.strip(),
                    order=2,
                    published=True,
                ),
            ]
        )


# ── The team directory ──────────────────────────────────────────────────


def _seed_team_photo(filename, title=""):
    """Import a member's bundled photo; same source key the team feature's
    seeder used, so a database seeded before this moved keeps its photos."""
    if MediaService is None:
        return ""
    path = os.path.join(os.path.dirname(__file__), "seed_media", "team", filename)
    item = MediaService().import_from_file(
        path, title=title, source_key="seed://team/" + filename
    )
    return item.url


# Section names must match the product's TEAM_GROUPS config, in page order.
TEAM_ROLES = [
    "Faculty",
    "PhD & Master Students",
    "Active Collaborators",
    "Technical Staff",
    "Former Members & Collaborators",
]

# Members exported from diversolab.us.es, in display order within each section.
# "affiliation" is set only when the site shows one; the seeder falls back to
# "Universidad de Sevilla". "photo" names a file bundled in seed_media/team/.
TEAM_MEMBERS = [
    {
        "name": "David Benavides",
        "position": "Full Professor",
        "email": "benavides@us.es",
        "link": "https://departamento.us.es/lsi/profesor/benavides-cuevas-david-felipe/",
        "links": [
            {
                "label": "Google Scholar",
                "url": "https://scholar.google.es/citations?user=2gPJKDIAAAAJ&hl=es",
            },
            {"label": "ORCID", "url": "https://orcid.org/0000-0002-8449-3273"},
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/david-benavides-cuevas-9283a5246/",
            },
        ],
        "photo": "david-benavides.jpg",
        "role": "Faculty",
    },
    {
        "name": "José A Galindo",
        "position": "Associate Professor",
        "links": [
            {
                "label": "Google Scholar",
                "url": "https://scholar.google.es/citations?user=uxDrE_8AAAAJ&hl=es",
            },
            {"label": "ORCID", "url": "https://orcid.org/0000-0001-9293-9784"},
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/jos%C3%A9-%C3%A1ngel-galindo-duarte-131b8322/",
            },
        ],
        "photo": "jose-a-galindo.jpg",
        "role": "Faculty",
    },
    {
        "name": "Pablo Neira",
        "position": "Associate Professor",
        "email": "pneira@us.es",
        "links": [
            {"label": "ORCID", "url": "https://orcid.org/0000-0002-4238-0385"},
        ],
        "photo": "pablo-neira.png",
        "role": "Faculty",
    },
    {
        "name": "F J. Domínguez-Mayo",
        "position": "Full Professor",
        "email": "fjdominguez@us.es",
        "link": "https://investigacion.us.es/sisius/sis_showpub.php?idpers=14147",
        "links": [
            {
                "label": "Google Scholar",
                "url": "https://scholar.google.com/citations?user=4X9Q5DvfAboC",
            },
            {"label": "ORCID", "url": "https://orcid.org/0000-0003-3502-8858"},
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/francisco-jos%C3%A9-dom%C3%ADnguez-mayo-410803b/",
            },
        ],
        "photo": "f-j-dominguez-mayo.jpg",
        "role": "Faculty",
    },
    {
        "name": "Megha Bhushan",
        "position": "Postdoctoral Researcher",
        "links": [
            {
                "label": "Google Scholar",
                "url": "https://scholar.google.co.in/citations?user=deFlwLIAAAAJ&hl=en",
            },
            {"label": "ORCID", "url": "https://orcid.org/0000-0003-4309-875X"},
        ],
        "photo": "megha-bhushan.jpg",
        "role": "Faculty",
    },
    {
        "name": "Miguel Olivero",
        "position": "Assistant Professor",
        "email": "molivero@us.es",
        "link": "https://idus.us.es/author-profiles/7155",
        "links": [
            {
                "label": "Google Scholar",
                "url": "https://scholar.google.es/citations?user=OxocuRUAAAAJ",
            },
            {"label": "ORCID", "url": "https://orcid.org/0000-0002-6627-3699"},
        ],
        "photo": "miguel-olivero.jpg",
        "role": "Faculty",
    },
    {
        "name": "Antonio Manuel Guitérrez-Fernandez",
        "position": "Assistant Professor",
        "email": "antonio.gutierrez@jku.at",
        "link": "https://prisma.us.es/investigador/5770",
        "links": [
            {
                "label": "Google Scholar",
                "url": "https://scholar.google.es/citations?user=e6TzriYAAAAJ&hl=es",
            },
            {"label": "ORCID", "url": "https://orcid.org/0000-0002-2669-5942"},
            {"label": "LinkedIn", "url": "https://www.linkedin.com/in/cefiro/"},
        ],
        "photo": "antonio-manuel-guiterrez-fernandez.webp",
        "role": "Faculty",
    },
    {
        "name": "Jesús Moreno León",
        "position": "Assistant Professor",
        "email": "jmorenol@us.es",
        "links": [
            {
                "label": "Google Scholar",
                "url": "https://scholar.google.com/citations?user=ADmHd7sAAAAJ&hl=es",
            },
            {"label": "ORCID", "url": "https://orcid.org/0000-0002-3821-5707"},
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/morenoleonjesus/?originalSubdomain=es",
            },
        ],
        "photo": "jesus-moreno-leon.jpg",
        "role": "Faculty",
    },
    {
        "name": "Jorge García",
        "position": "Associate Professor",
        "email": "jorgarcia@us.es",
        "links": [
            {
                "label": "Google Scholar",
                "url": "https://scholar.google.es/citations?user=O719x-wAAAAJ",
            },
            {"label": "ORCID", "url": "https://orcid.org/0000-0002-1300-4647"},
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/jorge-garcia-gutierrez-10296725/",
            },
        ],
        "photo": "jorge-garcia.jpg",
        "role": "Faculty",
    },
    {
        "name": "David Romero-Organvídez",
        "position": "Substitute Lecturer",
        "email": "drorganvidez@us.es",
        "link": "https://personal.us.es/drorganvidez/",
        "links": [
            {"label": "ORCID", "url": "https://orcid.org/0000-0002-8228-3483"},
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/davidromeroorganvidez/",
            },
        ],
        "photo": "david-romero-organvidez.jpg",
        "role": "Faculty",
    },
    {
        "name": "José A Zamudio",
        "position": "Ph.D. Student",
        "email": "jzamudio@us.es",
        "links": [
            {"label": "ORCID", "url": "https://orcid.org/0000-0002-5025-7424"},
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/joszamama/?_l=es_ES",
            },
        ],
        "photo": "jose-a-zamudio.jpg",
        "role": "PhD & Master Students",
    },
    {
        "name": "José Manuel Sánchez Ruiz",
        "position": "Ph.D. Student",
        "email": "jsanchez7@us.es",
        "links": [
            {"label": "ORCID", "url": "https://orcid.org/0009-0004-0436-5725"},
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/jos%C3%A9-manuel-s%C3%A1nchez-ruiz-b5315b227/?originalSubdomain=es",
            },
        ],
        "photo": "jose-manuel-sanchez-ruiz.jpg",
        "role": "PhD & Master Students",
    },
    {
        "name": "Antonio J Domínguez",
        "position": "Industrial PhD student candidate, working @datacrunch.io",
        "links": [
            {"label": "ORCID", "url": "https://orcid.org/0000-0003-1791-2471"},
            {"label": "LinkedIn", "url": "https://www.linkedin.com/in/antferdom/"},
        ],
        "photo": "antonio-j-dominguez.jpg",
        "role": "PhD & Master Students",
    },
    {
        "name": "Noelia López Durán",
        "position": "Ph.D. Student",
        "email": "nlopez1@us.es",
        "links": [
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/noelia-l%C3%B3pez-dur%C3%A1n-346380236/",
            },
        ],
        "photo": "noelia-lopez-duran.jpg",
        "role": "PhD & Master Students",
    },
    {
        "name": "Francisco Sebastián Benítez Ruis Díaz",
        "position": "M.Sc.",
        "email": "fbenitez1@us.es",
        "links": [
            {"label": "ORCID", "url": "https://orcid.org/0009-0007-8840-4868"},
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/francisco-ben%C3%ADtez-ruis-d%C3%ADaz-85685b2b1/",
            },
        ],
        "photo": "francisco-sebastian-benitez-ruis-diaz.jpg",
        "role": "PhD & Master Students",
    },
    {
        "name": "Jesús Fernández Romero",
        "position": "Ph.D. Student",
        "photo": "jesus-fernandez-romero.jpg",
        "role": "PhD & Master Students",
    },
    {
        "name": "Asmaa Hasan Sbaih",
        "position": "Ph.D. Student",
        "photo": "asmaa-hasan-sbaih.jpg",
        "role": "PhD & Master Students",
    },
    {
        "name": "Pablo Ramos Berciano",
        "position": "Ph.D. Student",
        "photo": "pablo-ramos-berciano.jpg",
        "role": "PhD & Master Students",
    },
    {
        "name": "Daniel Molina Torres",
        "position": "Ph.D. Student",
        "email": "daniel.molinator@gmail.com",
        "links": [
            {"label": "LinkedIn", "url": "http://www.linkedin.com/in/danmoltor"},
        ],
        "photo": "daniel-molina-torres.jpg",
        "role": "PhD & Master Students",
    },
    {
        "name": "Esther Rocío Valladolid Ortíz",
        "position": "Master Student",
        "email": "estvalort@alum.us.es",
        "links": [
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/esther-roc%C3%ADo-valladolid-ort%C3%ADz-4502552b5/",
            },
        ],
        "photo": "esther-rocio-valladolid-ortiz.jpg",
        "role": "PhD & Master Students",
    },
    {
        "name": "Salvador Muñoz-Hermoso",
        "position": "Postdoctoral Researcher",
        "email": "samu31@dipusevilla.es",
        "links": [
            {"label": "ORCID", "url": "https://orcid.org/0000-0002-8130-7869"},
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/salvador-mu%C3%B1oz-hermoso-840a5678/",
            },
        ],
        "photo": "salvador-munoz-hermoso.jpg",
        "role": "Active Collaborators",
    },
    {
        "name": "Ana Eva Chacón-Luna",
        "position": "Postdoctoral Researcher",
        "affiliation": "Universidad Estatal de Milagro, Ecuador",
        "email": "achaconl1@unemi.edu.ec",
        "link": "https://www.unemi.edu.ec/index.php/team/ana-chacon-luna/",
        "links": [
            {
                "label": "Google Scholar",
                "url": "https://scholar.google.es/citations?user=0QcmQIYAAAAJ&hl=es",
            },
        ],
        "photo": "ana-eva-chacon-luna.jpg",
        "role": "Active Collaborators",
    },
    {
        "name": "Víctor Rea Sánchez",
        "position": "Postdoctoral Researcher",
        "affiliation": "Universidad Estatal de Milagro, Ecuador",
        "email": "vreas@unemi.edu.ec",
        "link": "https://www.unemi.edu.ec/index.php/team/victor-rea-sanchez/",
        "links": [
            {"label": "ORCID", "url": "https://orcid.org/0000-0002-9170-9407"},
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/v%C3%ADctor-hugo-rea-s%C3%A1nchez-05a6a125/?trk=public_profile_samename-profile&originalSubdomain=ec",
            },
        ],
        "photo": "victor-rea-sanchez.jpg",
        "role": "Active Collaborators",
    },
    {
        "name": "Víctor Ramírez de la Corte",
        "position": "Developer",
        "email": "me@virako.es",
        "links": [
            {"label": "LinkedIn", "url": "https://www.linkedin.com/in/virako/"},
        ],
        "photo": "victor-ramirez-de-la-corte.jpg",
        "role": "Technical Staff",
    },
    {
        "name": "Guillermo Ciria González",
        "position": "Developer",
        "email": "gciria@us.es",
        "photo": "guillermo-ciria-gonzalez.jpg",
        "role": "Technical Staff",
    },
    {
        "name": "Alberto Valenzuela Muñoz",
        "position": "Developer",
        "email": "albertovalen14@gmail.com",
        "links": [
            {"label": "ORCID", "url": "https://orcid.org/0009-0002-8779-1273"},
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/alberto-valenzuela-mu%C3%B1oz-28b6553a5/",
            },
        ],
        "photo": "alberto-valenzuela-munoz.jpg",
        "role": "Technical Staff",
    },
    {
        "name": "Mario Rivas Becerra",
        "position": "Developer",
        "email": "mrivbec@gmail.com",
        "links": [
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/mario-rivas-becerra-b83587381/",
            },
        ],
        "photo": "mario-rivas-becerra.jpg",
        "role": "Technical Staff",
    },
    {
        "name": "Miguel Moreno Martín-Palomo",
        "position": "Developer",
        "email": "migmormar7@alum.us.es",
        "photo": "miguel-moreno-martin-palomo.png",
        "role": "Former Members & Collaborators",
    },
    {
        "name": "Javier Aponte",
        "position": "Developer",
        "email": "javapopoz@alum.us.es",
        "photo": "javier-aponte.jpg",
        "role": "Former Members & Collaborators",
    },
    {
        "name": "Antonio Germán Márquez Trujillo",
        "position": "Ph.D. Student",
        "email": "amtrujillo@us.es",
        "links": [
            {"label": "ORCID", "url": "https://orcid.org/0000-0002-7282-3386"},
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/antonio-germ%C3%A1n-m%C3%A1rquez-trujillo-0aaa63215/",
            },
        ],
        "photo": "antonio-german-marquez-trujillo.jpg",
        "role": "Former Members & Collaborators",
    },
    {
        "name": "Antonio Jiménez Ortega",
        "position": "Developer",
        "email": "ajimenez34@us.es",
        "links": [
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/antonio-jimenez-ortega-612284235/?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app",
            },
        ],
        "photo": "antonio-jimenez-ortega.jpg",
        "role": "Former Members & Collaborators",
    },
    {
        "name": "Rafael Harana Mancilla",
        "position": "Developer",
        "email": "rafharman@alum.us.es",
        "links": [
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/rafael-harana-58aa66278/",
            },
        ],
        "photo": "rafael-harana-mancilla.png",
        "role": "Former Members & Collaborators",
    },
    {
        "name": "Isabel Mylonás",
        "position": "Developer",
        "email": "isamyloje@alum.us.es",
        "links": [
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/isabela-mylon%C3%A1s-ojeda-306ab51a6/",
            },
        ],
        "photo": "isabel-mylonas.jpg",
        "role": "Former Members & Collaborators",
    },
    {
        "name": "Julio Navarro Rodríguez",
        "position": "Developer",
        "email": "jnavarro17@us.es",
        "links": [
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/julio-navarro-rodriguez-427985233/?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app",
            },
        ],
        "photo": "julio-navarro-rodriguez.jpg",
        "role": "Former Members & Collaborators",
    },
    {
        "name": "Pablo Pazo",
        "position": "Sysadmin",
        "email": "ppazo@us.es",
        "links": [
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/pablo-pazo-jim%C3%A9nez-947155155/",
            },
        ],
        "photo": "pablo-pazo.jpg",
        "role": "Former Members & Collaborators",
    },
    {
        "name": "Jose-Miguel Horcas",
        "position": "",
        "affiliation": "University of Malaga",
        "email": "horcas@uma.es",
        "link": "https://itis.uma.es/personal/jose-miguel-horcas-aguilera/",
        "links": [
            {
                "label": "Google Scholar",
                "url": "https://scholar.google.es/citations?user=BOtUSUwAAAAJ&hl=es",
            },
            {"label": "LinkedIn", "url": "https://www.linkedin.com/in/miguelijordan/"},
        ],
        "photo": "jose-miguel-horcas.webp",
        "role": "Former Members & Collaborators",
    },
    {
        "name": "Felipe Escalera González",
        "position": "",
        "affiliation": "University of Seville",
        "email": "fescalera@us.es",
        "links": [
            {"label": "ORCID", "url": "https://orcid.org/0000-0001-5512-4367"},
        ],
        "photo": "felipe-escalera-gonzalez.jpg",
        "role": "Former Members & Collaborators",
    },
    {
        "name": "Jorge Rodas-Silva",
        "position": "",
        "affiliation": "Universidad Estatal de Milagro, Ecuador",
        "email": "jrodass@unemi.edu.ec",
        "link": "https://www.unemi.edu.ec/index.php/team/jorge-rodas-silva/",
        "links": [
            {
                "label": "Google Scholar",
                "url": "https://scholar.google.com.ec/citations?user=4mRwvC0AAAAJ&hl=es",
            },
            {"label": "ORCID", "url": "https://orcid.org/0000-0001-6526-7740"},
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/jrodasss/?originalSubdomain=ec",
            },
        ],
        "photo": "jorge-rodas-silva.jpg",
        "role": "Former Members & Collaborators",
    },
    {
        "name": "Jesennia Cárdenas-Cobo",
        "position": "",
        "affiliation": "Universidad Estatal de Milagro, Ecuador",
        "email": "vicerrectorado_academico@unemi.edu.ec",
        "link": "https://www.unemi.edu.ec/index.php/team/jesennia-cardenas-cobo/",
        "links": [
            {
                "label": "Google Scholar",
                "url": "https://scholar.google.es/citations?user=fGGrG4kAAAAJ&hl=es",
            },
            {"label": "ORCID", "url": "https://orcid.org/0000-0001-8580-8743"},
        ],
        "photo": "jesennia-cardenas-cobo.jpg",
        "role": "Former Members & Collaborators",
    },
    {
        "name": "Cristian Vidal Silva",
        "position": "",
        "affiliation": "Universidad Católica del Norte, Chile",
        "email": "cvidal@utalca.cl",
        "links": [
            {
                "label": "Google Scholar",
                "url": "https://scholar.google.cl/citations?user=pePNm1IAAAAJ&hl=es",
            },
            {"label": "ORCID", "url": "https://orcid.org/0000-0002-1600-3447"},
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/cristian-vidal-silva-1a44bb21/?originalSubdomain=cl",
            },
        ],
        "photo": "cristian-vidal-silva.jpg",
        "role": "Former Members & Collaborators",
    },
    {
        "name": "Mariuxi Vinueza-Morales",
        "position": "Ph.D. Student",
        "affiliation": "Universidad Estatal de Milagro, Ecuador",
        "link": "https://www.unemi.edu.ec/index.php/team/mariuxi-vinueza-morales/",
        "links": [
            {
                "label": "Google Scholar",
                "url": "https://scholar.google.com.ec/citations?user=qU5lBlAAAAAJ&hl=es",
            },
            {"label": "ORCID", "url": "https://orcid.org/0000-0002-6760-6061"},
            {
                "label": "LinkedIn",
                "url": "https://www.linkedin.com/in/mariuxi-geovanna-vinueza-morales-2b050925/?originalSubdomain=ec",
            },
        ],
        "photo": "mariuxi-vinueza-morales.jpg",
        "role": "Former Members & Collaborators",
    },
]


class TeamSeeder(BaseSeeder):
    """The lab's team page, section by section, in display order."""

    replaces = ("splent_io.splent_feature_team",)

    def run(self):
        roles = {}
        for i, name in enumerate(TEAM_ROLES, start=1):
            role = Role(name=name, slug=slugify(name), order=i)
            db.session.add(role)
            roles[name] = role
        db.session.flush()

        objs = []
        for i, m in enumerate(TEAM_MEMBERS, start=1):
            tm = TeamMember(
                name=m["name"],
                slug=slugify(m["name"]),
                position=m.get("position", ""),
                affiliation=m.get("affiliation", "Universidad de Sevilla"),
                photo=_seed_team_photo(m["photo"], title=m["name"])
                if m.get("photo")
                else "",
                email=m.get("email", ""),
                link=m.get("link", ""),
                links=m.get("links", []),
                order=i,
                published=True,
            )
            tm.roles = [roles[m["role"]]]
            objs.append(tm)
        self.seed(objs)


# ── Tools ────────────────────────────────────────────────────────────────────
# The lab's catalogue of variability tools, which splent_feature_tools seeded
# up to 0.3 and now leaves to the product.

LAB_TOOLS = [
    {
        "name": "FLAMAPY",
        "summary": "FLAMA is a Python-based AAFM (Automated Analysis of Feature "
        "Models) framework that takes into consideration previous AAFM tool "
        "designs and enables multi-solver and multi-metamodel support for the "
        "integration of AAFM tooling on the Python ecosystem.",
        "website": "https://www.flamapy.org/",
        "github": "https://github.com/flamapy/",
        "logo_file": "flamapy.png",
        "status": "active",
    },
    {
        "name": "FLAMAPY CONF",
        "summary": "Web application providing tools to perform Interactive "
        "Configuration of Feature Models defined in UVL and other formats. It "
        "delegates execution of operations to a web worker that runs Flamapy via "
        "Pyodide (Python in the browser).",
        "website": "https://www.flamapy.org/",
        "github": "https://github.com/flamapy/flamapy.conf",
        "logo_file": "flamapy-conf.png",
        "status": "active",
    },
    {
        "name": "FLAMAPY IDE",
        "summary": "Web application providing tools to perform Automated Analysis "
        "of Feature Models defined in UVL (Universal Variability Language). It "
        "delegates execution to a web worker running Flamapy compiled to "
        "WebAssembly/Pyodide in the browser.",
        "website": "https://www.flamapy.org/",
        "github": "https://github.com/flamapy/flamapy-ide",
        "logo_file": "flamapy-ide.png",
        "status": "active",
    },
    {
        "name": "UVL",
        "summary": "UVL (Universal Variability Language) is a textual and formal "
        "language for modeling variability in software product lines. It allows "
        "features, relationships (mandatory, optional, alternative) and "
        "constraints to be described in a clear, readable and automatically "
        "processable way.",
        "website": "https://universal-variability-language.github.io/",
        "github": "https://github.com/universal-variability-language",
        "logo_file": "uvl.png",
        "status": "active",
    },
    {
        "name": "PERFORMANCE TRACKER",
        "summary": "Tool designed to track and compare different aspects of OSS "
        "repositories to assess their quality regarding performance metrics.",
        "website": "",
        "github": "https://github.com/diverso-lab/performance-tracker",
        "logo_file": "performance-tracker.png",
        "status": "active",
    },
    {
        "name": "TRANSFORMO",
        "summary": "Framework to perform migrations between relational databases "
        "using software product lines, obtaining custom SQL scripts compatible "
        "with each other.",
        "website": "",
        "github": "https://github.com/diverso-lab/transformo",
        "logo_file": "transformo.png",
        "status": "prototype",
    },
    {
        "name": "DEPEX",
        "summary": "Tool to automate the extraction of the dependency graph "
        "attributed to a software project along with its vulnerabilities, to "
        "facilitate subsequent automatic analysis in search of security risks.",
        "website": "",
        "github": "https://github.com/GermanMT/depex",
        "logo": "https://github.com/diverso-lab.png",
        "logo_file": "depex.png",
        "status": "prototype",
    },
    {
        "name": "WEBSPL",
        "summary": "Provides an interface for website modeling through different "
        "technologies, implementing a software product line of WordPress sites "
        "using an internal feature model. It delegates to FLAMA for feature model "
        "analysis.",
        "website": "",
        "github": "https://github.com/diverso-lab/webspl",
        "logo_file": "webspl.png",
        "status": "prototype",
    },
    {
        "name": "FM FACT LABEL",
        "summary": "Online web-based application that builds a feature-model "
        "characterization and generates its visualization as a fact label. Offers "
        "a web form to upload the FM and its metadata; currently UVL and "
        "FeatureIDE formats are supported.",
        "website": "",
        "github": "https://github.com/jmhorcas/fm_characterization",
        "logo": "https://github.com/diverso-lab.png",
        "logo_file": "fm-fact-label.png",
        "status": "prototype",
    },
    {
        "name": "SPL VISUALIZATION",
        "summary": "An implementation of a software product line (SPL) for the "
        "visualization design process (VDP) that allows generating customized "
        "visualizations following the best design practices in data "
        "visualization.",
        "website": "",
        "github": "https://github.com/diverso-lab/spl_visualization_design",
        "logo_file": "spl-visualization.png",
        "status": "prototype",
    },
    {
        "name": "FAMA-FW",
        "summary": "FaMa-FW is a framework for automated analysis of feature models "
        "integrating some of the most commonly used logic representations and "
        "solvers proposed in the literature (BDD, SAT and CSP solvers). FaMa is "
        "the first tool integrating different solvers for automated AAFM.",
        "website": "",
        "github": "https://github.com/diverso-lab/FaMA",
        "logo_file": "fama-fw.png",
        "status": "other",
    },
    {
        "name": "BETTY",
        "summary": "BeTTy is an extensible and highly configurable framework "
        "supporting BEnchmarking and TesTing on the analYses of feature models. "
        "Written in Java and distributed as a jar file, facilitating integration "
        "into external projects.",
        "website": "",
        "github": "https://github.com/isa-group/BeTTy",
        "logo_file": "betty.jpg",
        "status": "other",
    },
]


def _seed_tool_logo(filename, title=""):
    """Import a tool's bundled logo; same source key the tools feature's
    seeder used, so a database seeded before this moved keeps its logos."""
    if MediaService is None:
        return ""
    path = os.path.join(os.path.dirname(__file__), "seed_media", "tools", filename)
    item = MediaService().import_from_file(
        path, title=title, source_key="seed://tools/" + filename
    )
    return item.url


def _tool_slug(name):
    """The slug the tools feature's seeder gave each tool, so their addresses
    stay what they were."""
    return "-".join(name.lower().replace("/", " ").split())


def _github_owner_avatar(github_url):
    """The avatar of a repository's owner on GitHub, a logo to fall back on."""
    import re

    found = re.match(r"https?://github\.com/([^/]+)", github_url or "")
    return "https://github.com/{}.png".format(found.group(1)) if found else ""


class ToolsSeeder(BaseSeeder):
    """The lab's tools, in display order."""

    replaces = ("splent_io.splent_feature_tools",)

    def run(self):
        self.seed(
            [
                Tool(
                    name=t["name"],
                    slug=_tool_slug(t["name"]),
                    summary=t["summary"],
                    description="<p>{}</p>".format(t["summary"]),
                    github=t["github"],
                    website=t["website"],
                    logo=_seed_tool_logo(t["logo_file"], title=t["name"])
                    or t.get("logo")
                    or _github_owner_avatar(t["github"]),
                    status=t["status"],
                    order=i,
                    published=True,
                )
                for i, t in enumerate(LAB_TOOLS, start=1)
            ]
        )
