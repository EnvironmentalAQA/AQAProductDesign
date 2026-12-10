"""Paper 2 (Designing and making principles) practice questions: Section A product analysis (kind "pa"), Section B
commercial manufacture, and maths-skills questions for both papers.  Products are described in words (no images)."""
from gen.model import Q, P, T, lv


def S(qid, topic, text, marks, ms, d=2, title="", intro="", kind="", **kw):
    return Q(qid, topic, title=title, intro=intro, kind=kind, parts=[P(text, marks, ms, d=d, **kw)])


def E(qid, topic, text, marks, content, d=3, lk="discuss", title="", intro="", kind="", **kw):
    return Q(qid, topic, title=title, intro=intro, kind=kind, parts=[P(text, marks, lv(marks, lk) + content, d=d, **kw)])


def PA(qid, topic, product, parts, title):
    return Q(qid, topic, title=title, intro=product, kind="pa", parts=parts)


KETTLE = ("<b>Product A – an electric kettle.</b> Body: injection-moulded polypropylene with a brushed stainless steel band. Handle: polypropylene with a "
          "thermoplastic elastomer (TPE) over-moulded grip. Base: separate 360° power base. Capacity 1.7 litres. Mass-produced; sold for £24.")
CHAIRS = ("<b>Products B and C – two dining chairs.</b> Chair B: one-piece shell of polypropylene on a powder-coated low carbon steel frame, joined with "
          "bolts; stackable; mass produced. Chair C: solid beech, traditional mortise and tenon joints, clear lacquer finish; made in batches of 50.")
LAMP = ("<b>Product D – a desk lamp.</b> Die-cast aluminium base, extruded aluminium arm with steel springs, spun aluminium shade, powder-coated finish. "
        "Uses an LED module rated 6 W. Inspired by a 1930s design; flat-packed in a corrugated card box.")
TOY = ("<b>Product E – a child's stacking toy (ages 1–3).</b> Five rings of different sizes made from FSC-certified rubberwood, painted with water-based "
       "non-toxic paint, on a turned post fixed to a base with a dowel and PVA.")
BOTTLE = ("<b>Products F and G – two reusable water bottles.</b> Bottle F: double-walled vacuum-insulated 18/8 stainless steel, powder-coated, "
          "polypropylene screw cap with silicone seal; £28. Bottle G: blow-moulded Tritan copolyester, flip-top lid, £9.")

QUESTIONS = [
    # ================================================================== Section A: product analysis
    PA("PA-01", "analysis-evaluation", KETTLE, [
        P("Explain why polypropylene is a suitable material for the kettle body.", 3, ["Withstands boiling-water temperatures / good heat resistance for a thermoplastic",
          "Can be injection moulded into complex shapes / self-finishing so suitable for mass production", "Food safe, tough, low cost / good electrical insulator"], d=2),
        P("Explain the benefits to the user of the over-moulded TPE grip.", 3, ["Soft, non-slip grip improves control when pouring / safety", "Insulates the hand from heat",
          "Ergonomic comfort; adds colour / aesthetic contrast"], d=2),
        P("Evaluate the design of the kettle for safety and for sustainability.", 6, lv(6) + ["AO3: separate base allows cordless pouring – reduces tripping / spills; auto cut-off; insulated handle",
          "AO3: stainless band may get hot", "AO3: mixed materials (PP, TPE, steel) are hard to separate for recycling", "AO3: limescale / element failure may shorten life; repairability; energy use",
          "AO4: judgement and justified conclusion"], d=3),
    ], "Kettle"),
    PA("PA-02", "analysis-evaluation", CHAIRS, [
        P("Analyse and evaluate the suitability of each chair for large-scale production.", 12, lv(12) + [
          "AO4: chair B – injection-moulded shell made in one operation; consistent quality; high tooling cost spread over many units", "AO4: chair B – tube frame bent and welded on automated lines; bolted assembly; stackable for transport",
          "AO4: chair C – hardwood is costlier and variable; joints need skilled machining / CNC with jigs; assembly and finishing take longer",
          "AO4: chair C – batch production suits its market; higher price; can be repaired and has a premium appearance",
          "AO3: comparison of unit cost, speed, quality control and storage / distribution", "AO3: justified conclusion on which is more suitable and why"], d=4),
    ], "Two chairs"),
    PA("PA-03", "analysis-evaluation", LAMP, [
        P("Give two reasons why aluminium is used for the lamp arm.", 2, ["Lightweight so the arm is easy to balance / adjust", "Can be extruded to a constant profile / corrosion resistant / dissipates heat"], d=1),
        P("Describe how the shade could be made by metal spinning.", 4, ["A disc of aluminium sheet is clamped against a former (mandrel) on a lathe", "The disc and former rotate at speed",
          "A spinning tool / roller presses the metal progressively onto the former", "The edge is trimmed and the shade removed; annealing if needed"], d=3),
        P("Explain two benefits of using an LED module in the lamp.", 2, ["Low energy use / efficient – 6 W", "Long life / runs cool so it is safer and the shade does not overheat"], d=1),
    ], "Desk lamp"),
    PA("PA-04", "analysis-evaluation", TOY, [
        P("Explain why the toy uses water-based, non-toxic paint.", 2, ["Young children put toys in their mouths", "So the finish must meet toy safety standards (EN 71) / no harmful solvents or heavy metals"], d=1),
        P("Discuss the features of the toy that make it suitable for children aged 1 to 3.", 6, lv(6, "apply") + ["AO3: rings large enough not to be a choking hazard; rounded edges, no small parts",
          "AO3: bright colours and different sizes help learning (sorting, motor skills)", "AO3: rubberwood is hard and durable; smooth, no splinters", "AO3: post firmly fixed so it cannot detach",
          "AO4: sustainability: FSC timber; justified conclusion"], d=3),
    ], "Stacking toy"),
    PA("PA-05", "analysis-evaluation", BOTTLE, [
        P("Explain how the double-walled vacuum construction keeps drinks cold.", 3, ["A vacuum between the walls means there is no air to conduct or convect heat", "Heat transfer into the drink is greatly reduced",
          "Stainless steel walls are thin and the cap seals the opening"], d=2),
        P("Analyse and evaluate the two bottles from the point of view of a consumer who wants a sustainable choice.", 9, lv(9) + [
    "AO3: bottle F: very durable, lasts years; stainless steel highly recyclable; but high embodied energy in manufacture", "AO3: bottle G: lighter, lower embodied energy, cheaper, but shorter life and polymer from oil",
    "AO3: both replace single-use bottles – environmental benefit depends on how many times each is used", "AO4: mixed materials (powder coat, silicone, PP) affect end-of-life recycling",
    "AO3: justified conclusion on the better choice"], d=3),
    ], "Water bottles"),
]

QUESTIONS += [
    PA("PA-06", "analysis-evaluation", CHAIRS, [
        P("Describe two tests the manufacturer of chair B should carry out before it is sold.", 4, ["Static load / strength test: weights applied to the seat and back to check for failure (BS EN standards)",
          "to make sure it is safe for heavy users", "Fatigue test: repeated loading thousands of times / stability test for tipping / stacking", "to check durability over the product's life"], d=2),
        P("Explain why chair C has a lacquer finish.", 2, ["Protects the beech from moisture, stains and wear", "Enhances the grain / appearance and is easy to wipe clean"], d=1),
    ], "Testing chairs"),
    PA("PA-07", "analysis-evaluation", LAMP, [
        P("The lamp is 'inspired by a 1930s design'. Explain how its features reflect a design movement of that period.", 4, ["Bauhaus / Modernism / Art Deco named", "Form follows function: simple geometric forms, no decoration",
          "Use of modern industrial materials (tubular / sheet metal) and mass production", "Adjustable, functional design e.g. like the Anglepoise or Marianne Brandt's Kandem lamp"], d=3),
        P("Evaluate the decision to flat-pack the lamp in corrugated card.", 4, ["Flat-packing reduces volume so lower transport / storage costs and carbon", "Corrugated card protects against impact and is recyclable / biodegradable",
          "But the customer must assemble it – possible errors / need for instructions", "Judgement"], d=2),
    ], "Lamp design and packaging"),
    PA("PA-08", "analysis-evaluation", KETTLE, [
        P("The kettle sells for £24 and the manufacturing cost is £9.60. Calculate the manufacturing cost as a percentage of the selling price.", 2, ["9.60 / 24 × 100", "= 40%"], d=2, answer="40%"),
        P("Explain two ways the kettle's design could be changed to reduce its environmental impact.", 4, ["Fewer materials / single material for easy recycling", "Because separating materials is costly",
          "Better insulation / boil only what is needed (min fill markings / variable temperature)", "To reduce the energy used over its life"], d=2),
    ], "Kettle costs and impact"),
    PA("PA-09", "analysis-evaluation", TOY, [
        P("Explain why FSC certification matters to the buyers of the toy.", 2, ["Shows the rubberwood comes from responsibly managed forests", "Trees replanted / no illegal logging – ethical, sustainable purchase"], d=1),
        P("Describe how the rings could be produced in batches of 1000.", 4, ["Rubberwood boards cut to blanks / glued laminate", "Rings turned on a CNC lathe or cut with a CNC router / hole saw jig",
          "Edges radiused and sanded (tumbling)", "Painted by dipping / spraying in jigs, dried and quality checked"], d=3),
    ], "Making the toy"),
    PA("PA-10", "analysis-evaluation", BOTTLE, [
        P("Give two reasons why silicone is used for the seal in bottle F's cap.", 2, ["Flexible / elastic so it compresses to make a watertight seal", "Food safe / heat resistant / does not taint the drink"], d=1),
        P("Explain how bottle G is blow moulded.", 4, ["A parison (tube) of heated polymer is extruded or injection moulded", "The mould closes around the parison",
          "Compressed air is blown in so the polymer expands to the shape of the mould", "It cools, the mould opens and the bottle is ejected and trimmed"], d=2),
    ], "Bottle details"),
    # ================================================================== 3.2.1 design methods
    S("DE-01", "design-methods", "Explain what is meant by an iterative design process.", 3,
      ["Designing in repeated cycles of design, make (model / prototype), test and evaluate", "Each cycle uses feedback to refine the design", "Problems are found and fixed early; continues until the solution meets the specification"],
      d=1, title="Iterative design"),
    S("DE-02", "design-methods", "Explain what biomimicry is and give an example of a product inspired by nature.", 3,
      ["Copying forms, structures or processes from nature to solve design problems", "Example: Velcro from burrs / Shinkansen train nose from a kingfisher's beak / Speedo swimsuits from sharkskin",
       "Explanation of the feature copied"], d=1, title="Biomimicry"),
    S("DE-03", "design-methods", "Explain what is meant by user-centred design and two ways a designer can involve users.", 3,
      ["Design where the needs, wants and limitations of the users are central at every stage", "Interviews / questionnaires / focus groups", "User trials of models and prototypes / observation"],
      d=1, title="User-centred design"),
    E("DE-04", "design-methods", "Discuss the advantages and disadvantages of collaborative design in industry.", 6,
      ["AO4: teams of specialists (engineers, marketers, ergonomists) share expertise", "AO4: cloud-based CAD lets teams in different countries work at once / 24-hour development",
       "AO4: problems spotted earlier; more creative ideas", "AO4: risks: communication problems, time zones, IP security, conflicting opinions slowing decisions",
       "AO3: evaluation and justified conclusion"], d=3, title="Collaborative design"),
    # ================================================================== 3.2.2 design theory
    S("DT-01", "design-theory", "Describe three key features of products from the Bauhaus.", 3,
      ["Form follows function – simple, geometric shapes without decoration", "Use of modern materials such as tubular steel and glass", "Designed for mass production / affordable; primary colours"],
      d=1, title="Bauhaus"),
    S("DT-02", "design-theory", "Name a designer associated with each movement and one of their products: Arts and Crafts; Memphis; Art Nouveau.", 6,
      ["Arts and Crafts: William Morris / C. R. Ashbee", "e.g. Morris wallpaper / textile designs (Strawberry Thief)", "Memphis: Ettore Sottsass / Michele De Lucchi / Peter Shire",
       "e.g. Carlton bookcase / First chair", "Art Nouveau: Charles Rennie Mackintosh / Hector Guimard / Louis Comfort Tiffany", "e.g. Hill House ladder-back chair / Paris Métro entrances / Tiffany lamps"],
      d=2, title="Designers and movements"),
    E("DT-03", "design-theory", "Compare the Arts and Crafts movement with Modernism, referring to their aims, materials and methods of production.", 9,
      ["AO4: Arts and Crafts reacted against poor-quality industrial goods; valued handcraft, honest construction, natural forms", "AO4: natural materials – oak, copper, textiles; traditional joints; expensive one-offs",
       "AO4: Modernism embraced industry and machines; form follows function; no ornament", "AO4: modern materials – tubular steel, glass, plywood; designed for mass production / affordability",
       "AO4: examples (Morris, Gimson; Breuer's Wassily chair, Le Corbusier)", "AO3: evaluation of influence on later design; justified comparison"], d=4, title="Arts and Crafts and Modernism"),
    S("DT-04", "design-theory", "Describe two features of the work of Dieter Rams and explain his influence on modern products.", 4,
      ["Simple, functional forms; 'less but better'", "Uses neutral colours, clear controls, honest use of materials (Braun products)", "His ten principles of good design are widely used",
       "Influenced Apple products (e.g. the iPod / calculator app) and minimalist consumer electronics"], d=2, title="Dieter Rams"),
    S("DT-05", "design-theory", "Describe the key features of Art Deco products.", 3, ["Bold geometric shapes, zigzags, sunbursts and streamlining", "Luxurious materials – chrome, Bakelite, lacquer, exotic woods",
                                                                                        "Influenced by the machine age and ancient cultures (Egyptian); bright colours"], d=1, title="Art Deco"),
    # ================================================================== 3.2.3 technology and culture
    E("SE-01", "socio-economic", "Discuss how the Second World War and rationing affected furniture design in Britain.", 6,
      ["AO4: shortage of timber and materials; Utility Furniture Scheme (1942) set standard, simple designs", "AO4: efficient use of materials – minimal decoration, plywood / hardboard",
       "AO4: affordable, well-made furniture for families who had lost homes; points system", "AO4: post-war: new materials from military research (plywood moulding, aluminium) – e.g. Ernest Race's BA chair",
       "AO3: evaluation of the lasting influence (simple modern style)"], d=3, title="Utility furniture"),
    S("SE-02", "socio-economic", "Explain two ways in which globalisation has affected the design and manufacture of products.", 4,
      ["Manufacture moved to countries with lower labour costs", "Cheaper products but longer supply chains / transport emissions / ethical concerns",
       "Products designed for global markets (cultural sensitivity, standards)", "Design teams and suppliers worldwide linked by the internet / EDI"], d=2, title="Globalisation"),
    S("SE-03", "socio-economic", "Explain how the development of microelectronics changed the design of consumer products.", 3,
      ["Products became smaller and portable (miniaturisation)", "New functions became possible – programmable, smart, connected products", "Lower cost, mass production; form no longer dictated by mechanical parts"],
      d=2, title="Microelectronics"),
    S("SM-01", "social-moral", "Describe the four stages of the product life cycle and explain what a manufacturer may do in the decline stage.", 5,
      ["Introduction: launched, low sales, high promotion costs", "Growth: sales rise quickly, competitors appear", "Maturity: sales level off, market saturated", "Decline: sales fall",
       "In decline: redesign / update the product, cut price, re-brand or withdraw it"], d=1, title="Product life cycle"),
    E("SM-02", "social-moral", "Discuss the moral and ethical issues for a company that manufactures clothing and electronics overseas.", 9,
      ["AO4: working conditions and pay in factories; child labour; health and safety (e.g. Rana Plaza)", "AO4: environmental damage from production and transport; e-waste exported",
       "AO4: benefits – jobs and economic growth in developing countries; cheaper goods for consumers", "AO4: responsibility to audit suppliers / Fairtrade / Ethical Trading Initiative",
       "AO3: consumer pressure and transparency", "AO3: balanced evaluation with a justified conclusion"], d=4, title="Ethical manufacture"),
    S("SM-03", "social-moral", "Explain why a designer must be aware of cultural differences when designing products for a global market.", 3,
      ["Colours, symbols and names have different meanings in different cultures", "Products may need to suit different customs / religions / languages", "To avoid offence and make the product acceptable / sell well"],
      d=2, title="Cultural sensitivity"),
    # ================================================================== 3.2.4 / 3.2.5
    S("DP-01", "design-processes", "Explain the purpose of making models and prototypes during product development.", 4,
      ["To test function / mechanisms before investing in tooling", "To check ergonomics, size and proportion with users", "To get client / user feedback on appearance",
       "To find and solve manufacturing problems; reduce risk and cost"], d=1, title="Models and prototypes"),
    S("DP-02", "design-processes", "Describe how an iterative design process might be used in the commercial development of a new vacuum cleaner.", 4,
      ["A brief and specification produced from market research", "Concepts sketched, CAD modelled and rapid prototyped", "Prototypes tested (suction, noise, ergonomics) and user trials",
       "Design refined over many iterations (e.g. Dyson's 5127 prototypes) before tooling"], d=2, title="Commercial iteration"),
    S("AE-01", "analysis-evaluation", "Explain the value of third-party feedback when evaluating a prototype.", 3,
      ["Independent people (users, experts) give unbiased views", "They may spot problems the designer has missed", "Feedback from the target market shows whether the product will sell / meets their needs"],
      d=1, title="Third-party feedback"),
    S("AE-02", "analysis-evaluation", "Describe three methods a manufacturer could use to test and evaluate a new product.", 3,
      ["Testing against the specification / standards (e.g. BSI load tests)", "User trials / focus groups", "Expert reviews / comparison with competitor products / accelerated life testing"],
      d=1, title="Testing products"),
    # ================================================================== 3.2.6 / 3.2.7
    S("TP-01", "tools-processes", "Explain how the choice of process for making a casing depends on the number required.", 4,
      ["One-off / prototype: 3D printing or hand fabrication – no tooling cost", "Small batch: vacuum forming / CNC machining – cheap tooling",
       "Mass production: injection moulding – high tooling cost but low unit cost and fast", "So the process with the lowest total cost per unit for that quantity is chosen"], d=2, title="Process and quantity"),
    S("AC-01", "accuracy", "Explain what is meant by a tolerance and why tolerances are given on manufacturing drawings.", 3,
      ["The permissible variation from a stated dimension (e.g. 25 ± 0.1 mm)", "No process is perfectly accurate", "Parts within tolerance will still fit and work together; tighter tolerances cost more"],
      d=1, title="Tolerances"),
    S("AC-02", "accuracy", "Describe how a go/no-go gauge is used in quality control.", 3,
      ["A gauge with two ends made to the upper and lower limits of the tolerance", "The 'go' end must fit and the 'no-go' end must not fit", "Quick check of each part without measuring; rejects parts outside tolerance"],
      d=2, title="Go/no-go gauges"),
    S("AC-03", "accuracy", "Name a measuring tool suitable for each: the diameter of a 6 mm rod to 0.01 mm; the inside diameter of a tube; checking a corner is at 90°.", 3,
      ["Micrometer", "Vernier calliper (internal jaws) / digital calliper", "Engineer's try square"], d=1, title="Measuring tools"),
    # ================================================================== 3.2.8 responsible design
    E("RD-01", "responsible-design", "Discuss how a designer can reduce the environmental impact of a product over its life cycle.", 9,
      ["AO4: materials: recycled / renewable / low embodied energy; fewer materials; avoid toxic substances", "AO4: manufacture: efficient processes, less waste, renewable energy in factories",
       "AO4: distribution: lightweight / flat-pack, local production", "AO4: use: energy efficiency, durability, repairability, upgradeable",
       "AO4: disposal: design for disassembly, recycling codes, take-back schemes, biodegradable materials", "AO3: life cycle assessment to compare options; justified conclusion"],
      d=3, title="Life cycle impact"),
    S("RD-02", "responsible-design", "Name the 6 Rs of sustainability.", 3, ["Reduce, reuse", "Recycle, rethink", "Refuse, repair"], d=1, title="The 6 Rs"),
    S("RD-03", "responsible-design", "Explain what an EU / UK energy label shows and how it influences consumers.", 3,
      ["Energy efficiency rating on a scale (A to G)", "Annual energy consumption and other data (noise, capacity)", "Helps consumers compare products and choose efficient ones – lower running costs"],
      d=1, title="Energy labels"),
    S("RD-04", "responsible-design", "Explain the purpose of the WEEE directive.", 2,
      ["Requires waste electrical and electronic equipment to be collected and recycled", "Producers / retailers must take responsibility (take-back) so less goes to landfill / hazardous materials recovered"],
      d=2, title="WEEE"),
    S("RD-05", "responsible-design", "Explain what is meant by a circular economy.", 3,
      ["Products and materials are kept in use for as long as possible", "Through repair, reuse, remanufacture and recycling", "Instead of the linear 'take, make, dispose' model; designing out waste"],
      d=2, title="Circular economy"),
    # ================================================================== 3.2.9 / 3.2.10
    S("QM-01", "project-management", "Explain the difference between quality assurance and quality control.", 4,
      ["Quality assurance: systems and procedures across the whole organisation to make sure quality standards are met", "e.g. ISO 9001, staff training, documented procedures",
       "Quality control: inspecting and testing products / components at stages of production", "e.g. checking dimensions against tolerances, sampling, visual checks"], d=1, title="QA and QC"),
    S("QM-02", "project-management", "Explain how a Gantt chart helps plan the manufacture of a product.", 3,
      ["Shows each task against a timeline", "Shows the order of tasks and which can run at the same time", "Progress can be monitored against deadlines / resources planned"],
      d=1, title="Gantt charts"),
    S("QM-03", "project-management", "Explain what critical path analysis shows.", 2, ["The sequence of dependent tasks that determines the shortest possible project time", "A delay to any task on the critical path delays the whole project"],
      d=2, title="Critical path analysis"),
    S("ST-01", "standards", "Explain why British and international standards are important to designers and manufacturers.", 4,
      ["Set minimum requirements for safety, quality and performance", "Products made to standards are compatible / interchangeable (e.g. sizes, threads)",
       "Consumers trust products that meet standards (Kitemark)", "Needed to sell legally in some markets / for export (ISO, EN)"], d=1, title="Standards"),
    S("ST-02", "standards", "State what each stands for: BSI; ISO; CE.", 3, ["British Standards Institution", "International Organization for Standardization", "Conformité Européenne"], d=1, title="Standards bodies"),
    # ================================================================== maths skills
    S("MA-01", "maths-skills", "A rectangular box net is made from card measuring 400 mm × 300 mm. The net uses 78 000 mm². Calculate the percentage of the card wasted.", 3,
      ["Card area 400 × 300 = 120 000 mm²", "Waste = 120 000 − 78 000 = 42 000 mm²", "42 000 / 120 000 × 100 = 35%"], d=2, answer="35%", title="Waste in a net"),
    S("MA-02", "maths-skills", "A table top is 1.2 m long and 0.75 m wide and is made from 18 mm MDF costing £14 per square metre. Calculate the cost of the MDF, assuming no waste.", 2,
      ["Area = 1.2 × 0.75 = 0.9 m²", "0.9 × 14 = £12.60"], d=1, answer="£12.60", title="Cost of material"),
    S("MA-03", "maths-skills", r"An aluminium block measures 80 mm × 50 mm × 20 mm. The density of aluminium is 2.7 g/cm³. Calculate its mass in grams.", 3,
      ["Volume = 8 × 5 × 2 = 80 cm³", "Mass = density × volume", "80 × 2.7 = 216 g"], d=2, answer="216 g", title="Mass from density"),
    S("MA-04", "maths-skills", "A designer's drawing uses a scale of 1:5. A part measures 46 mm on the drawing. State its real length and the drawing length of a real 300 mm part.", 2,
      ["230 mm", "60 mm"], d=1, title="Scale drawings"),
    S("MA-05", "maths-skills", "A right-angled bracket has legs of 120 mm and 90 mm. Calculate the length of the diagonal brace needed to join their ends.", 2,
      [r"$\sqrt{120^2 + 90^2} = \sqrt{22\,500}$", "= 150 mm"], d=2, answer="150 mm", title="Pythagoras"),
    S("MA-06", "maths-skills", "A batch of 2000 stools costs £18 000 in tooling plus £6.50 per stool in materials and labour. Calculate the total cost per stool.", 3,
      ["Variable cost 2000 × 6.50 = £13 000", "Total 18 000 + 13 000 = £31 000", "31 000 / 2000 = £15.50 per stool"], d=2, answer="£15.50", title="Unit cost"),
    S("MA-07", "maths-skills", "A shaft is specified as 20 mm ± 0.05 mm. State the upper and lower limits, and whether a shaft measuring 19.94 mm is accepted.", 3,
      ["Upper limit 20.05 mm", "Lower limit 19.95 mm", "19.94 mm is below the lower limit: rejected"], d=1, title="Tolerance limits"),
    S("MA-08", "maths-skills", "In a user survey, the grip diameters preferred by 9 people were (mm): 32, 35, 30, 38, 35, 33, 35, 31, 36. Calculate the mean, median and mode.", 3,
      ["Mean 305 / 9 = 33.9 mm", "Median 35 mm (ordered: 30 31 32 33 35 35 35 36 38)", "Mode 35 mm"], d=2, title="Averages from survey data"),
    S("MA-09", "maths-skills", r"A cylindrical tin has a diameter of 75 mm and a height of 110 mm. Calculate its volume in cm³ to 1 decimal place.", 3,
      [r"Radius 3.75 cm, height 11 cm", r"$V = \pi r^2 h = \pi \times 3.75^2 \times 11$", "= 486.0 cm³"], d=3, answer="486.0 cm³", title="Volume of a cylinder"),
    S("MA-10", "maths-skills", "A ratio of 3:1 resin to hardener is required. How much of each is needed to make 220 ml of mixture?", 2, ["Resin 165 ml", "Hardener 55 ml"], d=1, title="Mixing ratios"),
    S("MA-11", "maths-skills", "A component's price rises from £4.80 to £5.40. Calculate the percentage increase.", 2, ["Increase 0.60", "0.60 / 4.80 × 100 = 12.5%"], d=1, answer="12.5%", title="Percentage change"),
    S("MA-12", "maths-skills", "Steel rod costs £3.20 per metre. Calculate the cost of rod needed to make 150 pins each 45 mm long, allowing 5 mm waste per pin.", 3,
      ["Length per pin 50 mm; 150 × 50 = 7500 mm", "= 7.5 m", "7.5 × 3.20 = £24.00"], d=2, answer="£24.00", title="Material for a batch"),
    S("MA-13", "maths-skills", "A circular table top of diameter 900 mm is cut from a square sheet of plywood 900 mm × 900 mm. Calculate the percentage of the sheet that is wasted.", 3,
      [r"Circle area $\pi \times 450^2 = 636\,173$ mm²", "Square 810 000 mm²; waste 173 827 mm²", "≈ 21.5%"], d=3, answer="21.5%", title="Waste cutting a circle"),
    S("MA-14", "maths-skills", "A packaging company sells boxes at £1.25 each. Fixed costs are £3000 and each box costs £0.65 to make. Calculate how many boxes must be sold to break even.", 2,
      ["Contribution per box 1.25 − 0.65 = £0.60", "3000 / 0.60 = 5000 boxes"], d=3, answer="5000 boxes", title="Break-even"),
    S("MA-15", "maths-skills", "A ramp rises 150 mm over a horizontal distance of 1.8 m. Calculate the angle of the ramp to the horizontal, to 1 decimal place.", 2,
      [r"$\tan\theta = 150 / 1800$", r"$\theta = 4.8^\circ$"], d=3, answer="4.8°", title="Angle of a ramp"),
    S("MA-16", "maths-skills", "A metal bar extends 0.3 mm under a load. Its original length is 250 mm. Calculate the strain.", 2, ["Strain = extension / original length", "0.3 / 250 = 0.0012"], d=2, answer="0.0012", title="Strain"),
]
