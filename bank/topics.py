"""AQA A-level Design and Technology: Product Design (7552) topic tree, from the specification (version 1.4), section 3.

Papers:
  7552/1 Technical principles: 120 marks, 2 hours 30 minutes, 30% of A-level. Mixture of short-answer and extended
         response questions on 3.1 (materials, processes, industrial practice, digital design, requirements, health and
         safety, IP, design for manufacture, feasibility, enterprise, design communication).
  7552/2 Designing and making principles: 80 marks, 1 hour 30 minutes, 20%. Section A product analysis (30 marks: short
         and extended answers on products shown in the paper); Section B commercial manufacture (50 marks).
  NEA (50%): a substantial design and make project, 100 marks (see nea.html).
At least 15% of the marks across the two papers assess maths (Appendix: maths requirements) and at least 10% science.

`kw` are (regex, weight) pairs used to sort the real AQA questions into topics (gen/pastidx.py).
"""

SECTIONS = [
    {"n": 0, "name": "Materials and their applications", "short": "Materials", "papers": (1,), "letter": "3.1.1", "group": "Paper 1"},
    {"n": 1, "name": "Performance characteristics of materials", "short": "Performance", "papers": (1,), "letter": "3.1.2", "group": "Paper 1"},
    {"n": 2, "name": "Enhancement of materials", "short": "Enhancement", "papers": (1,), "letter": "3.1.3", "group": "Paper 1"},
    {"n": 3, "name": "Forming, redistribution and addition processes", "short": "Processes", "papers": (1,), "letter": "3.1.4", "group": "Paper 1"},
    {"n": 4, "name": "The use of finishes", "short": "Finishes", "papers": (1,), "letter": "3.1.5", "group": "Paper 1"},
    {"n": 5, "name": "Modern industrial and commercial practice", "short": "Industry", "papers": (1,), "letter": "3.1.6", "group": "Paper 1"},
    {"n": 6, "name": "Digital design and manufacture", "short": "Digital", "papers": (1,), "letter": "3.1.7", "group": "Paper 1"},
    {"n": 7, "name": "The requirements for product design and development", "short": "Requirements", "papers": (1,), "letter": "3.1.8", "group": "Paper 1"},
    {"n": 8, "name": "Health and safety", "short": "Health and safety", "papers": (1,), "letter": "3.1.9", "group": "Paper 1"},
    {"n": 9, "name": "Protecting designs and intellectual property", "short": "IP", "papers": (1,), "letter": "3.1.10", "group": "Paper 1"},
    {"n": 10, "name": "Design for manufacturing, maintenance, repair and disposal", "short": "Design for manufacture", "papers": (1,), "letter": "3.1.11", "group": "Paper 1"},
    {"n": 11, "name": "Feasibility studies, enterprise and marketing", "short": "Enterprise", "papers": (1,), "letter": "3.1.12–13", "group": "Paper 1"},
    {"n": 12, "name": "Design communication", "short": "Communication", "papers": (1,), "letter": "3.1.14", "group": "Paper 1"},
    {"n": 13, "name": "Design methods, processes and theory", "short": "Design theory", "papers": (2,), "letter": "3.2.1–2", "group": "Paper 2"},
    {"n": 14, "name": "Technology and cultural changes", "short": "Culture", "papers": (2,), "letter": "3.2.3", "group": "Paper 2"},
    {"n": 15, "name": "Design processes, analysis and evaluation", "short": "Evaluation", "papers": (2,), "letter": "3.2.4–5", "group": "Paper 2"},
    {"n": 16, "name": "Tools, processes and accuracy", "short": "Accuracy", "papers": (2,), "letter": "3.2.6–7", "group": "Paper 2"},
    {"n": 17, "name": "Responsible design", "short": "Responsible", "papers": (2,), "letter": "3.2.8", "group": "Paper 2"},
    {"n": 18, "name": "Design for manufacture, project management and standards", "short": "Manufacture", "papers": (2,), "letter": "3.2.9–10", "group": "Paper 2"},
    {"n": 19, "name": "Maths skills for design and technology", "short": "Maths", "papers": (1, 2), "letter": "Maths", "group": "Both papers"},
]
MODULES = SECTIONS
OPTIONS, OPTION_NAME, OPTION_GROUP = {}, {}, {}
HEADING = {}

PAPERS = {
    1: {"code": "7552/1", "name": "Paper 1", "long": "Technical principles", "marks": 120, "time": "2 hours 30 minutes", "minutes": 150,
        "sections": (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 19), "pct": 30,
        "layout": "Mixture of short-answer and extended response questions, including calculations, on the technical principles (3.1)."},
    2: {"code": "7552/2", "name": "Paper 2", "long": "Designing and making principles", "marks": 80, "time": "1 hour 30 minutes", "minutes": 90,
        "sections": (13, 14, 15, 16, 17, 18, 19), "pct": 20,
        "layout": "Section A product analysis (30 marks): questions on products shown in the paper. Section B commercial manufacture (50 marks): "
                  "short and extended answers on designing and making principles (3.2)."},
}
REQUIRED_PRACTICALS = []

# (code, slug, name, section, summary, keywords)
_T = [
    # ---------------------------------------------------------------- 3.1.1
    ("3.1.1a", "classification", "Classification and selection of materials", 0,
     "Metals (ferrous, non-ferrous, alloys), woods (hardwoods, softwoods, manufactured boards), polymers (thermoplastics, thermosets, elastomers), papers "
     "and boards, composites, smart and modern materials; justifying material choices by properties, function, aesthetics, cost, manufacture and disposal.",
     [(r"classif|ferrous|non-ferrous|hardwood|softwood|thermoplastic|thermoset", 3), (r"suitab|justify|select.*material|material.*(used|chosen)", 2), (r"material", 1)]),
    ("3.1.1b", "testing-materials", "Investigating and testing materials", 0,
     "Workshop and industrial tests for tensile strength, toughness (Izod/Charpy), hardness (Brinell, Rockwell, Vickers), malleability, corrosion and "
     "conductivity; how tests are set up, what they measure and compare, and analysing test data.",
     [(r"\btest(s|ing)?\b.*(strength|hardness|tough)|tensile test|izod|charpy|brinell|vickers|rockwell", 7), (r"stress|strain|young'?s modulus", 6), (r"workshop test|industrial test", 6)]),
    # ---------------------------------------------------------------- 3.1.2
    ("3.1.2a", "papers-boards", "Papers, boards and polymer sheet", 1,
     "Layout, cartridge, tracing, bleed-proof paper; corrugated, bleached, duplex, mount, foil-lined card; foam board, fluted polypropylene, LDPE film, "
     "cellulose acetate, plastazote, PLA; scoring, folding, printing surface, recyclability; nets.",
     [(r"paper|card\b|cardboard|corrugated|duplex|board\b(?! game)", 4), (r"foam ?board|fluted polypropylene|cellulose acetate|plastazote|\bnet\b|translucen|packaging", 6), (r"packag", 2)]),
    ("3.1.2b", "woods", "Woods and manufactured boards", 1,
     "Stock forms (rough sawn, PSE, PAR); grain, warping, shrinkage, steam bending, laminating; pine, spruce, cedar, larch; oak, ash, beech, teak, "
     "mahogany, birch; plywood, MDF, chipboard, veneers.",
     [(r"timber|wood|hardwood|softwood|plywood|\bmdf\b|chipboard|veneer", 5), (r"\boak\b|beech|\bash\b|pine|teak|birch|mahogany|larch|cedar|spruce", 6), (r"grain|warp|seasoning", 4)]),
    ("3.1.2c", "metals", "Metals and alloys", 1,
     "Stock forms (sheet, plate, bar, tube, structural sections); low and medium carbon steel, stainless steel, cast iron, HSS; aluminium, copper, zinc, "
     "titanium, tin; brass, bronze, duralumin, pewter; properties and uses.",
     [(r"\bsteel|alumin|copper|brass|bronze|titanium|zinc|pewter|duralumin|cast iron|\btin\b", 6), (r"metal|alloy|ferrous|i ?-?beam", 3)]),
    ("3.1.2d", "polymers", "Polymers, elastomers and biodegradable polymers", 1,
     "Thermoplastics (LDPE, HDPE, PP, HIPS, ABS, PMMA, nylon, PVC, PET), thermosets (UF, MF, polyester and epoxy resin), elastomers (natural rubber, "
     "neoprene, silicone, TPE), biodegradable polymers (PLA, PHA, starch-based); properties and uses.",
     [(r"polymer|plastic|thermoplastic|thermoset|elastomer", 4), (r"\babs\b|acrylic|pmma|\bhips\b|polypropylene|polyethylene|\bpvc\b|\bpet\b|nylon|epoxy|polyester|melamine|urea", 6),
      (r"biodegradable|\bpla\b|bioplastic|silicone|neoprene|rubber", 6)]),
    ("3.1.2e", "composites-smart", "Composites, smart and modern materials", 1,
     "Composites (GRP, CFRP, Kevlar, concrete); smart materials (shape memory alloys and polymers, thermochromic and photochromic pigments, QTC, "
     "piezoelectrics); modern materials (graphene, metal foams, titanium dioxide, e-textiles, nanomaterials).",
     [(r"composite|\bgrp\b|\bcfrp\b|carbon fibre|glass fibre|kevlar", 7), (r"smart material|shape memory|thermochromic|photochromic|\bqtc\b|piezo", 8),
      (r"modern material|graphene|nano|metal foam|e-textile|titanium dioxide", 7)]),
    # ---------------------------------------------------------------- 3.1.3
    ("3.1.3", "enhancement", "Enhancement of materials", 2,
     "Polymer additives (plasticisers, fillers, stabilisers, flame retardants, anti-static, pigments, biodegradable additives); wood enhancement "
     "(seasoning, preservatives, laminating); metal heat treatments (annealing, hardening, tempering, case hardening, normalising) and work hardening.",
     [(r"anneal|harden|temper|case harden|normalis|heat treatment|work harden", 8), (r"additive|plasticiser|filler|stabiliser|flame retardant|anti-static", 8), (r"enhanc", 6), (r"season", 5)]),
    # ---------------------------------------------------------------- 3.1.4
    ("3.1.4a", "polymer-processes", "Polymer and paper processes", 3,
     "Injection moulding, extrusion, blow moulding, vacuum forming, rotational moulding, compression moulding, calendering, line bending, dip coating, "
     "3D printing; die cutting, creasing and folding of card.",
     [(r"injection mould|blow mould|vacuum form|extru|rotational mould|compression mould|calender|line bend", 8), (r"die cut|crease|perforat", 6), (r"mould", 2)]),
    ("3.1.4b", "metal-processes", "Metal processes", 3,
     "Sand casting, die casting, investment casting; forging, drop forging, press forming, spinning, rolling, drawing; turning, milling, drilling, "
     "sawing, CNC machining; welding (MIG, TIG, spot, oxy-acetylene), brazing, soldering.",
     [(r"casting|forg|press form|spinning|deep drawing|rolling|turning|lathe|milling", 7), (r"weld|braz|solder|rivet", 6), (r"sheet metal|fabricat", 3)]),
    ("3.1.4c", "wood-processes", "Wood processes", 3,
     "Wasting (sawing, planing, routing, turning), laminating, steam bending; wood joints (mortise and tenon, dovetail, finger, dowel, biscuit, "
     "housing, butt), knock-down fittings.",
     [(r"joint|mortise|tenon|dovetail|dowel|biscuit|housing|finger joint|lap joint", 7), (r"laminat|steam bend|router|routing|planing", 6), (r"wood ?work", 4)]),
    ("3.1.4d", "adhesives-fixings", "Adhesives, fixings, jigs and fixtures", 3,
     "PVA, epoxy, contact adhesive, polystyrene cement, hot glue, Tensol; screws, bolts, nuts, washers, rivets, knock-down fittings; jigs and "
     "fixtures for repeatable accuracy.",
     [(r"adhesive|\bpva\b|glue|tensol|contact adhesive", 7), (r"\bjig\b|fixture|template", 8), (r"screw|bolt|\bnut\b|rivet|knock[- ]down|fixing|fastening", 6)]),
    # ---------------------------------------------------------------- 3.1.5
    ("3.1.5", "finishes", "Finishes and printing", 4,
     "Paper and board finishes (laminating, varnishing, embossing, foil blocking, UV varnish) and printing (offset lithography, flexography, screen, "
     "digital, gravure); polymer finishes (self-finishing, polishing, printing, vinyl decals); metal finishes (painting, powder coating, galvanising, "
     "anodising, electroplating, dip coating); wood finishes (oils, stains, varnish, wax, paint, preservatives).",
     [(r"finish|powder coat|galvanis|anodis|electroplat|lacquer|varnish|stain|wax", 7), (r"print|lithograph|flexograph|screen print|gravure|emboss|foil block", 6), (r"paint", 3)]),
    # ---------------------------------------------------------------- 3.1.6
    ("3.1.6a", "scales-production", "Scales of production and efficient manufacture", 5,
     "One-off, batch, mass and continuous production; lean manufacturing, just in time (JIT), kanban; efficient use of materials (nesting, tessellation, "
     "standard sizes), sub-assembly, standard components, flexible manufacturing systems.",
     [(r"one-?off|batch production|mass production|continuous production|scale of production", 8), (r"lean manufactur|just in time|\bjit\b|kanban|kaizen", 8),
      (r"sub-?assembl|standard component|bought-in|nesting|tessellat|flexible manufactur", 7)]),
    ("3.1.6b", "computer-systems", "Computer systems in manufacture", 5,
     "Computer integrated manufacture (CIM), robotics, automated production lines, stock control, PDM, ERP; the impact on workforce, quality and cost.",
     [(r"\bcim\b|computer integrated|robot|automat", 7), (r"stock control|production line|computer system", 5)]),
    # ---------------------------------------------------------------- 3.1.7
    ("3.1.7", "cad-cam", "Digital design and manufacture", 6,
     "CAD (2D and 3D modelling, virtual testing, FEA, rendering), CAM (CNC routers, laser cutters, lathes, milling), rapid prototyping (SLA, FDM, SLS), "
     "electronic data interchange (EDI), production planning and control (PPC) networking.",
     [(r"\bcad\b|computer aided design|virtual model|\bfea\b|finite element|render", 7), (r"\bcam\b|\bcnc\b|laser cut|computer aided manufactur", 7),
      (r"rapid prototyp|3d print|stereolithograph|\bsla\b|\bsls\b|\bfdm\b|additive manufactur", 7), (r"electronic data interchange|\bedi\b|\bppc\b|master production schedule|\bmps\b|production, planning and control", 8)]),
    # ---------------------------------------------------------------- 3.1.8
    ("3.1.8a", "product-development", "Product development and improvement", 7,
     "Function, aesthetics, ergonomics, anthropometrics, user needs; reasons for developing and improving products (technology push, market pull, "
     "competition, new materials, legislation).",
     [(r"ergonomic|anthropometr|percentile", 7), (r"market pull|technology push|product development|improv", 5), (r"function|aesthetic", 2)]),
    ("3.1.8b", "inclusive-design", "Inclusive design", 7,
     "Designing for the widest range of users: age, disability, size, culture; user-centred design; universal design principles.",
     [(r"inclusive design|inclusiv|universal design|disab|elderly|impair|accessib|mobility aid", 8), (r"user[- ]centred", 6)]),
    # ---------------------------------------------------------------- 3.1.9
    ("3.1.9", "health-safety", "Health and safety", 8,
     "Safe working practices (risk assessment, COSHH, PPE, machine guards, HSE, safe handling); safety in products for the customer (BSI, Kitemark, CE "
     "and UKCA marks, toy safety, product recalls).",
     [(r"health and safety|risk assessment|\bcoshh\b|\bppe\b|\bhse\b|safety", 6), (r"kitemark|\bce mark|\bukca|recall|toy safety|sale of goods|consumer rights|safety precaution|mask", 7), (r"hazard|guard", 4)]),
    # ---------------------------------------------------------------- 3.1.10
    ("3.1.10", "intellectual-property", "Protecting designs and intellectual property", 9,
     "Copyright, design rights, registered designs, patents, trademarks, logos; open source and Creative Commons; how IP protects designers and "
     "manufacturers.",
     [(r"patent|copyright|trademark|trade mark|registered design|design right|intellectual property", 9), (r"creative commons|open source", 7)]),
    # ---------------------------------------------------------------- 3.1.11
    ("3.1.11", "design-for-manufacture", "Design for manufacturing, maintenance, repair and disposal", 10,
     "Design for ease of manufacture and assembly (fewer parts, standard components, snap fits), maintenance and repair, disassembly and recycling; "
     "planned obsolescence; product lifespan.",
     [(r"design for (manufactur|assembl|maintenance|disassembl|repair)|disassembl|ease of manufactur", 8), (r"planned obsolescence|repair|maintenance", 5)]),
    # ---------------------------------------------------------------- 3.1.12-13
    ("3.1.12", "feasibility", "Feasibility studies", 11,
     "Evaluating whether a design is viable before production: prototypes, user testing, market research, costing, manufacturing feasibility.",
     [(r"feasibility|viab", 8), (r"prototype|market research", 3)]),
    ("3.1.13", "enterprise-marketing", "Enterprise and marketing", 11,
     "Entrepreneurship, crowdfunding, venture capital, co-operatives, Fairtrade; marketing (the 4 Ps, branding, target market, product placement), "
     "the role of the marketing department.",
     [(r"enterprise|entrepreneur|crowdfund|venture capital|co-?operative|fairtrade|fair trade", 8), (r"marketing|market their|social media|brand|target market|advertis", 6)]),
    # ---------------------------------------------------------------- 3.1.14
    ("3.1.14", "design-communication", "Design communication", 12,
     "Sketching, isometric and oblique, perspective, orthographic (third angle) projection, exploded and sectional views, rendering, flow charts, "
     "mood boards, models and CAD presentations.",
     [(r"orthographic|third angle|isometric|oblique|perspective|exploded|sectional view", 8), (r"sketch|drawing type|drawing|render|communicat|mood board|instruction booklet|instructions", 4)]),
    # ---------------------------------------------------------------- 3.2.1-2
    ("3.2.1", "design-methods", "Design methods and the iterative design process", 13,
     "Iterative design, user-centred design, systems thinking, collaborative design, design briefs and specifications, research and analysis, "
     "biomimicry and other approaches to generating ideas.",
     [(r"iterative|user[- ]centred|systems approach|design brief|specification", 6), (r"biomimicry|collaborat|primary research|research method", 6)]),
    ("3.2.2", "design-theory", "Design theory: movements and designers", 13,
     "Design styles and movements (Arts and Crafts, Art Nouveau, Art Deco, Bauhaus, De Stijl, Modernism, Memphis, Post-modernism, streamlining) and "
     "designers (e.g. Marcel Breuer, Charles and Ray Eames, Philippe Starck, Dieter Rams, Marianne Brandt, William Morris, Alessi, Raymond Templier).",
     [(r"arts and crafts|art nouveau|art deco|bauhaus|de stijl|modernis|memphis|post-?modern|streamlin", 9), (r"designer|movement|style", 3),
      (r"breuer|eames|starck|dieter rams|brandt|morris|alessi|dyson|mackintosh|gaudi", 8)]),
    # ---------------------------------------------------------------- 3.2.3
    ("3.2.3a", "socio-economic", "Socio-economic influences and technology", 14,
     "Post-war rationing and utility furniture, the rise of consumerism, globalisation; major developments in technology (microelectronics, new "
     "materials, the internet); their impact on design and manufacture.",
     [(r"socio-?economic|utility furniture|rationing|post-?war|consumer", 7), (r"globalis|microelectronic|technolog(y|ical) (development|change)", 6)]),
    ("3.2.3b", "social-moral", "Social, moral and ethical issues; product life cycle", 14,
     "Ethical manufacturing and working conditions, fair trade, cultural sensitivity, planned obsolescence; the product life cycle (introduction, growth, "
     "maturity, decline).",
     [(r"moral|ethic|social|cultur|working conditions|exploit", 6), (r"product life ?cycle|introduction.*growth.*maturity|decline", 8)]),
    # ---------------------------------------------------------------- 3.2.4-5
    ("3.2.4", "design-processes", "Design processes and prototype development", 15,
     "Design processes from brief to final product, prototype and model development, testing and modifying prototypes, iterative design in industry.",
     [(r"prototyp|model(l)?ing|mock-?up", 5), (r"design process", 6)]),
    ("3.2.5", "analysis-evaluation", "Critical analysis and evaluation", 15,
     "Testing and evaluating commercial products against specifications, third-party feedback, user trials, focus groups, BSI tests; product analysis "
     "(function, materials, manufacture, cost, sustainability).",
     [(r"evaluat|analyse and evaluate|product analysis", 5), (r"third[- ]party|focus group|user trial|feedback", 7)]),
    # ---------------------------------------------------------------- 3.2.6-7
    ("3.2.6", "tools-processes", "Selecting tools, equipment and processes", 16,
     "Choosing appropriate hand and machine tools, equipment and processes for the material, scale of production and accuracy required.",
     [(r"tool|equipment|machine", 3), (r"select.*process|appropriate process", 5)]),
    ("3.2.7", "accuracy", "Accuracy in design and manufacture", 16,
     "Tolerances, allowances, datum points, measuring tools (vernier callipers, micrometers), go/no-go gauges, jigs and templates for accuracy.",
     [(r"toleranc|accuracy|accurate|precision", 7), (r"vernier|micrometer|go[ /-]no[ -]go|datum|gauge", 8)]),
    # ---------------------------------------------------------------- 3.2.8
    ("3.2.8", "responsible-design", "Responsible design and sustainability", 17,
     "Environmental issues (life cycle assessment, carbon footprint, the 6 Rs, recycling and disposal, WEEE), conservation of energy and resources, "
     "renewable energy, eco labels, circular economy.",
     [(r"sustainab|environment|carbon footprint|life cycle assessment|\blca\b|recycl|6 ?rs|reuse|reduce", 6), (r"eco[- ]?label|energy rating|weee|circular economy|renewable", 7)]),
    # ---------------------------------------------------------------- 3.2.9-10
    ("3.2.9", "project-management", "Design for manufacture, quality and project management", 18,
     "Planning for accuracy and efficiency (Gantt charts, critical path analysis, flow charts), quality assurance and quality control (inspection, "
     "testing, tolerances, ISO 9001, TQM), production schedules.",
     [(r"quality assurance|quality control|\bqa\b|\bqc\b|inspection|\btqm\b", 8), (r"gantt|critical path|flow ?chart|schedul|six sigma|post-production test|x-ray|barcode", 7)]),
    ("3.2.10", "standards", "National and international standards", 18,
     "British Standards (BSI), European (EN) and international (ISO) standards, CE and UKCA marking, the Kitemark; why standards matter to designers.",
     [(r"british standard|\bbsi\b|\biso\b|\ben\b \d|standards", 8), (r"kitemark|\bce\b|ukca", 5)]),
    # ---------------------------------------------------------------- maths
    ("M", "maths-skills", "Maths skills", 19,
     "Arithmetic and numerical computation (ratio, percentages, standard form), handling data (mean, median, mode, charts, interpreting data), graphs, "
     "geometry and trigonometry (area, volume, Pythagoras, angles), material quantities and costs, scale and tolerances.",
     [(r"\bcalculat", 5), (r"percentage|ratio|\bvolume\b|\bdensity|mm²|cm³|£ ?\d", 2), (r"pythagoras|trigonometr", 4), (r"\bmean\b|median", 3)]),
]

TOPICS = []
for i, (code, slug, name, sec, summary, kw) in enumerate(_T):
    s = next(x for x in SECTIONS if x["n"] == sec)
    TOPICS.append({"code": code, "slug": slug, "name": name, "module": sec, "section": s["name"], "summary": summary, "kw": kw, "papers": s["papers"],
                   "order": i, "option": None, "group": s["group"], "rps": []})
BY_SLUG = {t["slug"]: t for t in TOPICS}
assert len(BY_SLUG) == len(TOPICS)
