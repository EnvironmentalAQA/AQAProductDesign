"""A* deep dives for AQA A-level Design and Technology: Product Design (7552)."""
from _svg import *


def screw(x0, x1, y=200):
    pts = []
    x = x0
    up = True
    while x <= x1:
        pts.append((x, y - 22 if up else y + 22))
        x += 18
        up = not up
    return "M" + " L".join(f"{a},{b}" for a, b in pts)


IM = svg(820, 380,
    text(410, 24, "Injection moulding (thermoplastics)", 15, weight="700"),
    '<polygon points="170,60 250,60 225,165 195,165" fill="#8a93a3" fill-opacity=".25" stroke="#8a93a3" stroke-width="2"/>', text(210, 50, "hopper", 12, weight="700"),
    *[circle(185 + (i % 4) * 14, 80 + (i // 4) * 14, 5, "blue", fo=.7) for i in range(16)],
    '<rect x="150" y="165" width="420" height="70" rx="6" fill="none" stroke="#6b7280" stroke-width="3"/>', text(360, 258, "barrel", 12, cls="mu"),
    *[f'<rect x="{x}" y="152" width="44" height="12" fill="#e03131" fill-opacity=".7"/><rect x="{x}" y="236" width="44" height="12" fill="#e03131" fill-opacity=".7"/>' for x in (300, 360, 420, 480)],
    text(410, 140, "heaters", 12, weight="700", fill=C["red"]),
    g(path(screw(160, 520), "purple", 4), only="1 2"),
    g(f'<g><path d="{screw(160, 520)}" stroke="#7c3aed" stroke-width="4" fill="none"/><animateTransform attributeName="transform" type="translate" values="0 0;18 0;0 0" dur="0.6s" repeatCount="indefinite"/></g>', only="2"),
    g(path(screw(200, 560), "purple", 4), only="3 4"), g(path(screw(160, 520), "purple", 4), only="5"),
    g(path("M330,180 L560,180 L560,220 L330,220 Z", "orange", 0, fill="#f08c00", fill_opacity=".55"), text(445, 200, "molten polymer", 12, weight="700"), only="2"),
    g(text(110, 200, "screw|rotates", 11, cls="mu"), only="2"), g(text(110, 200, "ram|forward", 11, weight="700", fill=C["purple"]), line(100, 225, 150, 225, "purple"), only="3"),
    # mould
    g('<rect x="580" y="120" width="70" height="160" fill="#8a93a3" fill-opacity=".45" stroke="#6b7280"/><rect x="650" y="120" width="70" height="160" fill="#8a93a3" fill-opacity=".45" stroke="#6b7280"/>',
      '<rect x="630" y="160" width="40" height="80" fill="var(--paper,#fafafa)" stroke="#6b7280"/>', only="1 2"),
    g('<rect x="580" y="120" width="70" height="160" fill="#8a93a3" fill-opacity=".45" stroke="#6b7280"/><rect x="650" y="120" width="70" height="160" fill="#8a93a3" fill-opacity=".45" stroke="#6b7280"/>',
      '<rect x="630" y="160" width="40" height="80" fill="#f08c00" fill-opacity=".7" stroke="#6b7280"/>', only="3 4"),
    g(text(650, 300, "cooled by water channels,|held under pressure", 11, weight="700", fill=C["blue"]), *[circle(600, y, 6, "blue", fo=.6) for y in (140, 260)], *[circle(700, y, 6, "blue", fo=.6) for y in (140, 260)], only="4"),
    g('<rect x="580" y="120" width="70" height="160" fill="#8a93a3" fill-opacity=".45" stroke="#6b7280"/><rect x="720" y="120" width="70" height="160" fill="#8a93a3" fill-opacity=".45" stroke="#6b7280"/>',
      '<rect x="690" y="160" width="28" height="80" fill="#f08c00" fill-opacity=".8"/>', line(790, 200, 760, 200, "ink", 3), text(745, 300, "mould opens;|ejector pins push|product out", 11, weight="700"), only="5"),
    text(650, 104, "mould (steel)", 12, weight="700"),
)
IM_CAPS = [
    "Thermoplastic <b>granules</b> (e.g. ABS, HIPS, PP) are fed from the hopper into the barrel. Colourants can be added as masterbatch.",
    "The <b>Archimedean screw</b> rotates, carrying granules forward past the <b>heaters</b>; friction and heat <b>melt</b> the polymer (plasticise it).",
    "The screw acts as a <b>ram</b>, forcing a measured shot of molten polymer at high pressure through the nozzle into the <b>mould cavity</b>.",
    "Pressure is held while the polymer <b>cools</b> (water-cooled mould) so it does not shrink away from the cavity (avoiding sink marks).",
    "The mould <b>opens</b> and <b>ejector pins</b> push the product out. Cycle times are seconds, so unit cost is very low once the expensive mould is paid for: ideal for <b>mass production</b>.",
]

# ---------------------------------------------------------------- stress-strain
def sx(e):
    return 90 + e * 2200


def sy(s):
    return 330 - s * 0.55


SS = svg(820, 380,
    axes(90, 330, 760, 40, "strain (schematic: elastic region stretched for clarity)", "stress / MPa", [], [(sy(v), str(v)) for v in (0, 100, 200, 300, 400, 500)]),
    path(smooth([(sx(0.02), sy(250)), (sx(0.03), sy(262)), (sx(0.06), sy(330)), (sx(0.12), sy(440)), (sx(0.2), sy(490)), (sx(0.26), sy(470)), (sx(0.3), sy(400))]), "blue", 3.5),
    path(f"M{sx(0)},{sy(0)} L{sx(0.02)},{sy(250)}", "green", 4),
    circle(sx(0.02), sy(250), 6, "red", fo=1), text(sx(0.02) + 12, sy(250) + 16, "yield point (elastic limit)", 12, "start", weight="700", fill=C["red"]),
    circle(sx(0.2), sy(490), 6, "purple", fo=1), text(sx(0.2), sy(490) - 18, "ultimate tensile strength", 12, weight="700", fill=C["purple"]),
    circle(sx(0.3), sy(400), 6, "ink", fo=1), text(sx(0.3) + 10, sy(400), "fracture", 12, "start", weight="700"),
    text(sx(0.024), sy(110), "elastic region: gradient =", 12, "start", weight="700", fill=C["green"]), text(sx(0.024), sy(85), "Young's modulus (stiffness)", 12, "start", weight="700", fill=C["green"]),
    text(sx(0.13), sy(330), "plastic deformation: permanent", 12, weight="700", fill=C["blue"]),
    text(sx(0.26), sy(420), "necking", 12, "end", weight="700", fill=C["grey"]),
)

DEEP = [
    dict(topic="polymer-processes", title="Injection moulding, stage by stage",
         intro="Top answers explain <b>why</b> each stage matters for quality and cost, not just what happens.",
         blocks=[
             ("anim", "The injection moulding cycle", IM, IM_CAPS),
             ("table", ["Design feature", "Why it is needed"], [
                 ["Draft angle (1–2°)", "Lets the product release from the mould without dragging or damage"],
                 ["Uniform wall thickness", "Even cooling: avoids sink marks, warping and long cycle times"],
                 ["Ribs and webs", "Add stiffness without thick sections"],
                 ["Radiused corners", "Better material flow; reduce stress concentrations"],
                 ["Bosses", "Moulded-in locations for screws or inserts, reducing assembly parts"],
             ]),
             ("tip", "Evaluate economics with numbers: a mould may cost £20,000+, but at 30 s per cycle and 10,000s of units, tooling cost per unit falls to pence. That is why it suits <b>high-volume</b> production only."),
             ("model", "Explain why a product designer would specify a draft angle and uniform wall thickness for an injection moulded casing.", 4, [
                 "A draft angle tapers the walls so the product can be ejected from the mould easily.",
                 "Without it, the part could stick, be scratched or distorted, increasing rejects.",
                 "Uniform wall thickness means the polymer cools at an even rate.",
                 "This prevents sink marks/warping and keeps the cycle time short, reducing unit cost.",
             ]),
             ("pitfalls", ["Saying thermosets are injection moulded in the same way (they cure, so cannot be remelted).", "Forgetting ejector pin marks, sprues and split lines as evidence of the process.", "Calling it suitable for one-off production."]),
         ]),
    dict(topic="testing-materials", title="Tensile testing and reading the graph",
         intro="Use the graph to compare materials: <b>stiffness</b> (gradient), <b>strength</b> (UTS) and <b>ductility</b> (strain at fracture).",
         blocks=[
             ("fig", SS, "Typical stress–strain curve for a ductile metal such as mild steel (illustrative)."),
             ("steps", [
                 ("Set-up", "A standard test piece is clamped in a tensile testing machine and pulled with a steadily increasing load until it breaks."),
                 ("Measured", "The load applied and the extension of the test piece are recorded throughout; the results are plotted as a graph."),
                 ("Compared", "Test pieces of the same size and shape are used so that different materials can be compared fairly (a workshop version uses equal strips and hung weights)."),
                 ("What AQA asks", "You must describe how the test is set up and what it measures and compares. Calculating stress, strain or Young's modulus is not on the 7552 specification."),
             ]),
             ("table", ["Property", "Read from the graph", "Design meaning"], [
                 ["Stiffness", "Gradient of the straight section", "Resists bending (beams, frames)"],
                 ["Yield strength", "End of the straight section", "Maximum working load before permanent deformation"],
                 ["Tensile strength", "Highest point", "Maximum load before failure"],
                 ["Ductility", "Strain at fracture", "Can be drawn into wire or press-formed"],
                 ["Toughness", "Area under the curve", "Absorbs energy without fracturing"],
             ]),
             ("pitfalls", ["Confusing strength with stiffness or hardness.", "Describing the result without saying how the test was made fair (same size and shape of test piece).", "Saying a brittle material has a large plastic region."]),
         ]),
    dict(topic="scales-production", title="Choosing a scale of production",
         intro="Exam questions give a product and a volume. Justify your choice with <b>tooling, labour, unit cost and flexibility</b>.",
         blocks=[
             ("table", ["Scale", "Volume", "Tooling / set-up", "Labour", "Unit cost", "Example"], [
                 ["One-off (bespoke)", "1", "Minimal; general tools", "Highly skilled", "Very high", "Architect-designed staircase"],
                 ["Batch", "Tens to thousands", "Jigs, templates, moulds reused", "Skilled/semi-skilled", "Medium", "Furniture ranges, bakery products"],
                 ["Mass", "Tens of thousands+", "Very high: dedicated lines, injection moulds", "Low skill, automated", "Low", "Kettles, phone cases"],
                 ["Continuous", "Non-stop, 24/7", "Extremely high", "Mostly automated, monitoring", "Very low", "Steel, paper, petrochemicals"],
             ]),
             ("flow", ["Volume needed?", "Can tooling cost be spread over enough units?", "Is flexibility (variety, changes) important?", "Choose scale and justify with unit-cost reasoning"]),
             ("tip", "Mention <b>just-in-time</b> and <b>lean</b> manufacturing for batch/mass production: smaller stock holdings reduce costs and waste but need reliable suppliers."),
         ]),
    dict(topic="maths-skills", title="Maths skills that appear on every paper",
         intro="About 15% of the marks are maths. Show the formula, substitution, answer and <b>units</b>.",
         blocks=[
             ("model", "A designer cuts 12 circular discs of diameter 80 mm from a 340 × 260 mm sheet. Calculate the percentage of material wasted.", 4, [
                 "Area of sheet = 340 × 260 = 88,400 mm².",
                 "Area of one disc = π × 40² = 5026.5 mm²; 12 discs = 60,319 mm².",
                 "Waste = 88,400 − 60,319 = 28,081 mm².",
                 "% waste = 28,081 ÷ 88,400 × 100 = 31.8%.",
             ]),
             ("model", "A product is drawn at a scale of 1:5. A dimension on the drawing measures 42 mm. What is the real dimension?", 1, ["42 × 5 = 210 mm."]),
             ("model", "A batch of 500 products costs £1,200 for tooling and £3.40 per unit in materials and labour. Find the cost per unit.", 2, [
                 "Total = 1,200 + 500 × 3.40 = £2,900.",
                 "Cost per unit = 2,900 ÷ 500 = £5.80.",
             ]),
             ("pitfalls", ["Using the diameter instead of the radius.", "Missing units or rounding too early.", "Percentages of the wrong total (waste ÷ sheet, not waste ÷ product)."]),
         ]),
]
