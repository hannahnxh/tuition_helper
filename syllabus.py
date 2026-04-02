"""
Singapore MOE Secondary Mathematics Syllabus (2020)
Source: Official MOE G2/G3 Mathematics & Additional Mathematics Syllabuses

Structure:
  SYLLABUS[stream][subject][level][strand][topic] = {learning_outcomes, key_concepts, ...}

  stream  : "G2" | "G3"
  subject : "Mathematics" | "Additional Mathematics"
  level   : "Sec 1" | "Sec 2" | "Sec 3/4" | "Sec 5"
"""

# ── Topic lists for mastery tracking & question bank ──────────────────────────

TOPICS = {
    "Number & Algebra": [
        "Numbers & Their Operations",
        "Ratio & Proportion",
        "Percentage",
        "Rate & Speed",
        "Algebraic Expressions & Formulae",
        "Functions & Graphs",
        "Equations & Inequalities",
        "Set Language & Notation",
        "Matrices",
        # A-Math
        "Quadratic Functions",
        "Surds",
        "Polynomials & Partial Fractions",
        "Binomial Expansions",
        "Exponential & Logarithmic Functions",
        "Sequences & Series",
    ],
    "Geometry & Measurement": [
        "Angles, Triangles & Polygons",
        "Congruence & Similarity",
        "Pythagoras' Theorem & Trigonometry",
        "Mensuration",
        "Properties of Circles",
        "Coordinate Geometry",
        "Vectors In 2 Dimensions",
        # A-Math
        "Trigonometric Functions, Identities And Equations",
        "Coordinate Geometry In 2 Dimensions",
        "Proofs in Plane Geometry",
    ],
    "Statistics & Probability": [
        "Data Handling & Analysis",
        "Probability",
    ],
    "Calculus": [
        "Differentiation & Integration",
    ],
}

ALL_TOPICS = [t for group in TOPICS.values() for t in group]

# ─────────────────────────────────────────────────────────────────────────────
# FULL SYLLABUS — keyed by [stream][subject][level]
# Each level is a dict of strands → list of topic blocks
# Each topic block: {title, outcomes, concepts, mistakes, tips}
# ─────────────────────────────────────────────────────────────────────────────

SYLLABUS = {

    # ═════════════════════════════════════════════════════════════════════════
    # G3 MATHEMATICS
    # ═════════════════════════════════════════════════════════════════════════
    "G3": {
        "Mathematics": {
            "Sec 1": {
                "Number & Algebra": [
                    {
                        "title": "N1 · Numbers & Their Operations",
                        "outcomes": [
                            "Primes and prime factorisation",
                            "HCF and LCM by prime factorisation; squares, cubes, square/cube roots",
                            "Negative numbers, integers, rational numbers, real numbers and four operations",
                            "Calculations with calculator",
                            "Representation and ordering on the number line; use of <, >, ≤, ≥",
                            "Approximation and estimation: decimal places, significant figures",
                        ],
                        "concepts": ["Prime factorisation", "HCF & LCM", "Rational vs irrational numbers", "Rounding (d.p. & s.f.)", "BODMAS / order of operations"],
                        "mistakes": ["Rounding to wrong number of s.f.", "Incorrect order of operations", "Negative × negative = positive (sign rules)"],
                        "tips": "Always state what you are rounding to. For s.f., start counting from the first non-zero digit.",
                    },
                    {
                        "title": "N2 · Ratio & Proportion",
                        "outcomes": [
                            "Ratios involving rational numbers; simplest form",
                            "Problems involving ratio",
                        ],
                        "concepts": ["Equivalent ratios", "Simplest form", "Sharing in a ratio"],
                        "mistakes": ["Not simplifying to lowest terms", "Mixing up part:part and part:whole"],
                        "tips": "Convert all quantities to the same unit before forming a ratio.",
                    },
                    {
                        "title": "N3 · Percentage",
                        "outcomes": [
                            "Expressing one quantity as a percentage of another",
                            "Comparing two quantities by percentage; percentages > 100%",
                            "Increasing/decreasing by a given percentage; percentage point",
                            "Reverse percentages; problems involving percentages",
                        ],
                        "concepts": ["% change = change/original × 100", "Reverse %: divide by multiplier", "Percentage point vs percentage change"],
                        "mistakes": ["Using new value instead of original as base", "Confusing percentage point with percentage change"],
                        "tips": "Reverse %: if result = 80%, divide by 0.8 to find original. Draw a clear 'before/after' table.",
                    },
                    {
                        "title": "N4 · Rate & Speed",
                        "outcomes": [
                            "Average rate, speed, constant speed and average speed",
                            "Conversion of units (e.g. km/h to m/s)",
                            "Problems involving rate and speed",
                        ],
                        "concepts": ["Speed = Distance ÷ Time", "Average speed = total distance ÷ total time", "Unit conversion: ÷3.6 for km/h → m/s"],
                        "mistakes": ["Average speed ≠ average of speeds when times differ", "Unit conversion errors"],
                        "tips": "Average speed uses total distance over total time, not the mean of two speeds.",
                    },
                    {
                        "title": "N5 · Algebraic Expressions & Formulae",
                        "outcomes": [
                            "Using letters to represent numbers; interpreting algebraic notation",
                            "Evaluation of expressions and formulae; substitution",
                            "Translation of real-world situations into algebraic expressions",
                            "nth term of a sequence",
                            "Addition, subtraction and simplification of linear expressions",
                            "Use of brackets and extraction of common factors",
                        ],
                        "concepts": ["Like terms", "Distributive law", "Common factor", "nth term"],
                        "mistakes": ["Sign errors when expanding brackets with negative multiplier", "Forgetting to multiply every term inside brackets"],
                        "tips": "Check your expansion by substituting x = 1 or x = 2.",
                    },
                    {
                        "title": "N6 · Functions & Graphs",
                        "outcomes": [
                            "Cartesian coordinates in two dimensions",
                            "Graph of ordered pairs as a relationship between two variables",
                            "Linear functions y = ax + b; gradients (positive and negative)",
                        ],
                        "concepts": ["Gradient = Δy/Δx", "y-intercept", "y = mx + c"],
                        "mistakes": ["Plotting (y, x) instead of (x, y)", "Computing gradient as Δx/Δy"],
                        "tips": "Plot at least 3 points and use a ruler. Gradient = rise over run.",
                    },
                    {
                        "title": "N7 · Equations & Inequalities",
                        "outcomes": [
                            "Concept of equation; solving linear equations in one variable",
                            "Solving simple fractional equations reducible to linear",
                            "Formulating a linear equation to solve word problems",
                        ],
                        "concepts": ["Balance method", "Multiply through by LCM to clear fractions", "Define variable clearly"],
                        "mistakes": ["Not multiplying every term when clearing fractions", "Arithmetic slips with negative terms"],
                        "tips": "Always define your variable (e.g. 'Let x = …'). Verify by substituting back.",
                    },
                ],
                "Geometry & Measurement": [
                    {
                        "title": "G1 · Angles, Triangles & Polygons",
                        "outcomes": [
                            "Right, acute, obtuse and reflex angles",
                            "Vertically opposite, supplementary, complementary angles",
                            "Parallel lines: corresponding, alternate, co-interior (interior) angles",
                            "Properties of triangles, special quadrilaterals, regular polygons",
                            "Angle sum of interior and exterior angles of convex polygons",
                            "Construction using compasses, ruler, protractor",
                        ],
                        "concepts": ["Alternate angles (Z)", "Corresponding angles (F)", "Co-interior angles sum to 180° (C)", "Interior angle sum = (n−2)×180°", "Exterior angle of triangle = sum of two non-adjacent interior angles"],
                        "mistakes": ["Not stating reason (e.g. 'AB∥CD, alternate angles')", "Confusing alternate and corresponding", "Using exterior angle sum formula for interior or vice versa"],
                        "tips": "Always state the geometric reason for every angle step. The examiner needs to see your reasoning.",
                    },
                    {
                        "title": "G5 · Mensuration",
                        "outcomes": [
                            "Area of parallelogram and trapezium",
                            "Perimeter and area of composite plane figures",
                            "Volume and surface area of prism and cylinder",
                            "Unit conversion: cm² ↔ m², cm³ ↔ m³",
                        ],
                        "concepts": ["Area of trapezium = ½(a+b)h", "Volume of prism = base area × height", "Curved SA of cylinder = 2πrh", "Total SA of cylinder = 2πr² + 2πrh"],
                        "mistakes": ["Using diameter instead of radius in circle formulas", "Forgetting to include both circular ends for total SA"],
                        "tips": "Leave answers in terms of π unless told to evaluate. Always state units.",
                    },
                ],
                "Statistics & Probability": [
                    {
                        "title": "S1 · Data Handling & Analysis",
                        "outcomes": [
                            "Collecting, classifying and tabulating data",
                            "Interpreting tables, bar graphs, pictograms, line graphs, pie charts",
                            "Advantages/disadvantages of different representations",
                            "Identifying misleading statistical diagrams",
                        ],
                        "concepts": ["Discrete vs continuous data", "Frequency table", "Reading scales carefully"],
                        "mistakes": ["Misreading scale on axes", "Drawing conclusions beyond what data shows"],
                        "tips": "When asked why a diagram is misleading, look for: truncated y-axis, unequal intervals, missing labels.",
                    },
                ],
            },

            "Sec 2": {
                "Number & Algebra": [
                    {
                        "title": "N2 · Ratio & Proportion (continued)",
                        "outcomes": [
                            "Map scales (distance and area)",
                            "Direct and inverse proportion",
                        ],
                        "concepts": ["Scale factor k: area scale = k²", "Direct proportion: y = kx", "Inverse proportion: y = k/x"],
                        "mistakes": ["Forgetting to square the scale for area", "Mixing direct and inverse proportion"],
                        "tips": "For map scales and areas, always square the linear scale factor.",
                    },
                    {
                        "title": "N5 · Algebraic Expressions & Formulae (continued)",
                        "outcomes": [
                            "Expansion of products of algebraic expressions",
                            "Changing the subject of a formula",
                            "Use of (a±b)² and a²−b² identities",
                            "Factorisation: common factor, grouping",
                            "Factorisation of quadratic expressions ax²+bx+c",
                            "Multiplication/division of simple algebraic fractions",
                            "Addition/subtraction of algebraic fractions with linear or quadratic denominators",
                        ],
                        "concepts": ["(a+b)² = a²+2ab+b²", "(a−b)² = a²−2ab+b²", "a²−b² = (a+b)(a−b)", "Factorisation by grouping", "LCM of denominators"],
                        "mistakes": ["Sign error in (a−b)²", "Cancelling terms instead of factors in fractions", "Missing negative sign when changing subject"],
                        "tips": "Always check factorisation by expanding back. For algebraic fractions find LCM of denominators first.",
                    },
                    {
                        "title": "N6 · Functions & Graphs (continued)",
                        "outcomes": [
                            "Quadratic functions y = ax²+bx+c",
                            "Graphs of quadratics: shape, maximum/minimum, symmetry",
                        ],
                        "concepts": ["Parabola opens up (a>0) or down (a<0)", "Axis of symmetry x = −b/2a", "Vertex is max or min point"],
                        "mistakes": ["Confusing minimum and maximum with sign of a", "Wrong axis of symmetry"],
                        "tips": "Sketch the parabola: mark x-intercepts, y-intercept, and vertex.",
                    },
                    {
                        "title": "N7 · Equations & Inequalities (continued)",
                        "outcomes": [
                            "Solving linear inequalities; representing on number line",
                            "Graphs of linear equations in two variables",
                            "Simultaneous linear equations: substitution, elimination, graphical",
                            "Solving quadratic equations by factorisation",
                            "Formulating equations to solve problems",
                        ],
                        "concepts": ["Flip inequality when multiplying/dividing by negative", "Elimination: match coefficients", "Substitution: express one variable in terms of the other"],
                        "mistakes": ["Forgetting to flip inequality sign", "Sign errors in elimination", "Forgetting to find both variables in simultaneous equations"],
                        "tips": "For simultaneous equations, always verify by substituting both values into BOTH original equations.",
                    },
                ],
                "Geometry & Measurement": [
                    {
                        "title": "G2 · Congruence & Similarity",
                        "outcomes": [
                            "Congruent and similar figures",
                            "Properties of similar triangles/polygons: equal angles, proportional sides",
                            "Enlargement and reduction of plane figures",
                            "Solving problems involving congruence and similarity",
                        ],
                        "concepts": ["Congruence: SSS, SAS, AAS, RHS", "Similarity: AA, SSS, SAS", "Scale factor k: area ratio = k²"],
                        "mistakes": ["Matching vertices in wrong order", "Confusing length ratio and area ratio"],
                        "tips": "Write congruence/similarity statements with vertices in corresponding order (e.g. △ABC ≅ △DEF).",
                    },
                    {
                        "title": "G4 · Pythagoras' Theorem & Trigonometry",
                        "outcomes": [
                            "Pythagoras' theorem; identifying right-angled triangles",
                            "Trigonometric ratios (sin, cos, tan) for acute angles",
                            "Finding unknown sides and angles in right-angled triangles",
                        ],
                        "concepts": ["a²+b²=c² (c = hypotenuse)", "SOH-CAH-TOA", "Common triples: 3-4-5, 5-12-13"],
                        "mistakes": ["Using wrong trig ratio", "Calculator in wrong mode (DEG vs RAD)", "Not identifying hypotenuse correctly"],
                        "tips": "Label O, A, H relative to the angle first. Check calculator is in DEG mode.",
                    },
                    {
                        "title": "G5 · Mensuration (continued)",
                        "outcomes": [
                            "Volume and surface area of pyramid, cone and sphere",
                        ],
                        "concepts": ["Vol of pyramid = ⅓ × base area × h", "Vol of cone = ⅓πr²h", "Vol of sphere = (4/3)πr³", "SA of sphere = 4πr²", "Curved SA of cone = πrl"],
                        "mistakes": ["Using radius instead of slant height l for cone CSA", "Forgetting base area for total SA"],
                        "tips": "Slant height l = √(r²+h²). For total SA of cone = πrl + πr².",
                    },
                ],
                "Statistics & Probability": [
                    {
                        "title": "S1 · Data Handling (continued)",
                        "outcomes": [
                            "Dot diagrams, histograms, stem-and-leaf diagrams",
                            "Mean, mode, median as measures of central tendency",
                            "Mean for grouped data; purposes and uses of averages",
                        ],
                        "concepts": ["Median = middle value when sorted", "Mode = most frequent", "Mean for grouped data: use class midpoints", "Back-to-back stem-and-leaf for comparison"],
                        "mistakes": ["Not sorting data before finding median", "Using class boundaries instead of midpoints for estimated mean"],
                        "tips": "For even number of data: median = average of two middle values. For grouped mean, use midpoint of each interval.",
                    },
                    {
                        "title": "S2 · Probability",
                        "outcomes": [
                            "Probability as a measure of chance",
                            "Probability of single events; listing all outcomes",
                        ],
                        "concepts": ["P(A) = favourable/total", "0 ≤ P(A) ≤ 1", "P(A') = 1 − P(A)"],
                        "mistakes": ["Counting outcomes without listing systematically", "P > 1 (impossible)"],
                        "tips": "Draw a sample space or list all outcomes systematically before calculating.",
                    },
                ],
            },

            "Sec 3/4": {
                "Number & Algebra": [
                    {
                        "title": "N1 · Indices (Standard Form)",
                        "outcomes": [
                            "Standard form A×10ⁿ (1 ≤ A < 10, n integer)",
                            "Positive, negative, zero and fractional indices",
                            "Laws of indices",
                        ],
                        "concepts": ["aᵐ·aⁿ=aᵐ⁺ⁿ", "aᵐ÷aⁿ=aᵐ⁻ⁿ", "(aᵐ)ⁿ=aᵐⁿ", "a⁰=1", "a⁻ⁿ=1/aⁿ", "a^(1/n)=ⁿ√a"],
                        "mistakes": ["Adding indices when bases differ", "a^(m/n) sign errors", "Standard form: A must satisfy 1 ≤ A < 10"],
                        "tips": "For fractional indices: a^(m/n) = (ⁿ√a)ᵐ. Root first, then power — easier numbers.",
                    },
                    {
                        "title": "N6 · Functions & Graphs (Sec 3/4)",
                        "outcomes": [
                            "Sketching quadratics in forms y=(x−p)²+q, y=(x−a)(x−b), negatives",
                            "Graphs of power functions y=axⁿ (n = −2,−1,0,1,2,3)",
                            "Graphs of exponential functions y=kaˣ (a>1)",
                            "Estimating gradient of a curve by drawing a tangent",
                        ],
                        "concepts": ["Vertex form y=(x−p)²+q: vertex at (p,q)", "x-intercepts from y=(x−a)(x−b)", "Exponential growth/decay shape", "Tangent line gradient approximation"],
                        "mistakes": ["Wrong vertex from y=(x−p)²+q (sign of p)", "Confusing y=x² and y=x³ shapes"],
                        "tips": "For y=(x−p)²+q the vertex is (p, q) — note the sign. Mark x-intercepts, y-intercept and vertex on sketch.",
                    },
                    {
                        "title": "N7 · Equations & Inequalities (Sec 3/4)",
                        "outcomes": [
                            "Quadratic equations: factorisation, formula, completing the square, graphical",
                            "Fractional equations reducible to quadratic",
                            "Linear inequalities in one variable (including simultaneous inequalities)",
                            "Formulating quadratic equations for problems",
                        ],
                        "concepts": ["Quadratic formula: x=(−b±√(b²−4ac))/2a", "Completing the square: x²+px+q → (x+p/2)²−(p/2)²+q", "Discriminant: >0 two roots, =0 one root, <0 no real roots"],
                        "mistakes": ["Sign error in quadratic formula (−b not b)", "Not setting equation to zero first", "Rejecting negative answers without checking context"],
                        "tips": "Always set = 0 before factorising. For word problems, check if negative answers are valid in context.",
                    },
                    {
                        "title": "N8 · Set Language & Notation",
                        "outcomes": [
                            "Set notation: ∪, ∩, ∈, ∉, ⊆, ⊂, A', ∅, ξ",
                            "Union and intersection of two sets",
                            "Venn diagrams",
                        ],
                        "concepts": ["A∪B: all elements in A or B", "A∩B: elements in both", "A': complement (not in A)", "Venn diagram regions"],
                        "mistakes": ["Confusing ∪ and ∩", "Counting elements in overlapping region twice"],
                        "tips": "Always fill in the intersection region first when completing a Venn diagram.",
                    },
                    {
                        "title": "N9 · Matrices",
                        "outcomes": [
                            "Displaying information in a matrix; interpreting data",
                            "Scalar multiplication; addition, subtraction, multiplication of matrices",
                            "Solving problems using matrices",
                        ],
                        "concepts": ["Matrix dimensions m×n", "Matrix multiplication: (m×n)(n×p)=(m×p)", "Multiplication NOT commutative (AB ≠ BA)"],
                        "mistakes": ["Multiplying matrices with incompatible dimensions", "Swapping row and column in multiplication"],
                        "tips": "Check dimensions before multiplying: inner dimensions must match. Result dimensions = outer dimensions.",
                    },
                ],
                "Geometry & Measurement": [
                    {
                        "title": "G2 · Congruence & Similarity (Sec 3/4)",
                        "outcomes": [
                            "Scale drawings",
                            "Construction of perpendicular bisectors and angle bisectors",
                            "Proving triangles congruent or similar",
                            "Ratio of areas of similar plane figures",
                            "Ratio of volumes of similar solids",
                        ],
                        "concepts": ["Congruence: SSS, SAS, AAS, RHS", "Similarity: AA, SAS, SSS", "Area ratio = k²", "Volume ratio = k³"],
                        "mistakes": ["Forgetting to cube for volume ratio when given length ratio", "Incomplete congruence proof (missing reason)"],
                        "tips": "State the type of congruence/similarity clearly (e.g. 'SAS'). For volume: cube the linear scale factor.",
                    },
                    {
                        "title": "G3 · Properties of Circles",
                        "outcomes": [
                            "Symmetry: equal chords equidistant from centre; perpendicular bisector through centre",
                            "Tangents from external point equal; bisects angle between tangents",
                            "Angle in semicircle = 90°; angle between tangent and radius = 90°",
                            "Angle at centre = 2 × angle at circumference",
                            "Angles in same segment equal; opposite segments supplementary",
                        ],
                        "concepts": ["Angle at centre = 2× angle at circumference", "Angles in same segment are equal", "Cyclic quadrilateral: opposite angles sum to 180°", "Tangent ⊥ radius at point of contact"],
                        "mistakes": ["Confusing angle at centre with angle at circumference", "Missing reason (must quote circle theorem)"],
                        "tips": "Always quote the circle theorem by name as your reason (e.g. 'angle at centre = 2× angle at circumference').",
                    },
                    {
                        "title": "G4 · Trigonometry (Sec 3/4)",
                        "outcomes": [
                            "Extending sine and cosine to obtuse angles",
                            "Area of triangle = ½ab sin C",
                            "Sine rule and cosine rule for any triangle",
                            "2D and 3D problems: elevation, depression, bearings",
                        ],
                        "concepts": ["Sine rule: a/sin A = b/sin B = c/sin C", "Cosine rule: a²=b²+c²−2bc cos A", "Area = ½ab sin C", "Ambiguous case: two possible triangles when using sine rule"],
                        "mistakes": ["Ambiguous case: only giving one angle when sin θ has two solutions", "Bearing: forgetting to measure clockwise from North, 3-digit format"],
                        "tips": "For bearings, always draw a North line at EACH point. Use cosine rule when you have SAS or SSS.",
                    },
                    {
                        "title": "G5 · Mensuration (Sec 3/4)",
                        "outcomes": [
                            "Arc length and sector area as fractions of circle",
                            "Area of segment",
                            "Radian measure (conversion between radians and degrees)",
                        ],
                        "concepts": ["Arc length = (θ/360°)×2πr or rθ (rad)", "Sector area = (θ/360°)×πr² or ½r²θ (rad)", "Segment area = sector − triangle", "π rad = 180°"],
                        "mistakes": ["Mixing degrees and radians in same formula", "Segment = sector − triangle (not + )"],
                        "tips": "For radian questions: check units. If θ in radians, use arc = rθ and sector = ½r²θ directly.",
                    },
                    {
                        "title": "G6 · Coordinate Geometry",
                        "outcomes": [
                            "Gradient from two points; length of line segment",
                            "Equation of straight line y=mx+c",
                            "Geometric problems using coordinates",
                        ],
                        "concepts": ["Gradient = (y₂−y₁)/(x₂−x₁)", "Length = √[(Δx)²+(Δy)²]", "Midpoint = ((x₁+x₂)/2, (y₁+y₂)/2)", "Perpendicular gradient = −1/m"],
                        "mistakes": ["Inverting gradient (Δx/Δy)", "Wrong sign for perpendicular gradient"],
                        "tips": "For perpendicular bisector: find midpoint → find perp gradient → use y−y₁=m(x−x₁).",
                    },
                    {
                        "title": "G7 · Vectors in Two Dimensions",
                        "outcomes": [
                            "Notation: column vector, AB⃗, bold a, magnitudes",
                            "Vectors as directed line segments; translation",
                            "Position vectors; magnitude",
                            "Sum/difference of vectors; multiplication by scalar",
                            "Geometric problems using vectors",
                        ],
                        "concepts": ["AB⃗ = OB⃗ − OA⃗", "|v| = √(x²+y²)", "Parallel: one vector is scalar multiple of other", "Collinear points: vectors parallel and share a point"],
                        "mistakes": ["Wrong direction for AB⃗ vs BA⃗", "Not simplifying final vector expression"],
                        "tips": "Express everything in terms of the two base vectors given. AB⃗ = b − a (position vectors).",
                    },
                ],
                "Statistics & Probability": [
                    {
                        "title": "S1 · Statistics (Sec 3/4)",
                        "outcomes": [
                            "Quartiles and percentiles",
                            "Range, IQR and standard deviation as measures of spread",
                            "Cumulative frequency diagrams and box-and-whisker plots",
                            "Standard deviation for grouped and ungrouped data",
                            "Comparing datasets using mean and standard deviation",
                        ],
                        "concepts": ["IQR = Q3 − Q1", "Box plot: min, Q1, median, Q3, max", "Standard deviation measures spread around mean", "Smaller SD = more consistent"],
                        "mistakes": ["Reading median from CF curve at n instead of n/2", "Not drawing dotted lines when reading from CF curve"],
                        "tips": "When comparing, comment on BOTH the average (mean/median) AND spread (SD/IQR). Say which is better and why.",
                    },
                    {
                        "title": "S2 · Probability (Sec 3/4)",
                        "outcomes": [
                            "Combined events using possibility diagrams and tree diagrams",
                            "Addition of probabilities (mutually exclusive events)",
                            "Multiplication of probabilities (independent events)",
                        ],
                        "concepts": ["P(A or B) = P(A)+P(B) for mutually exclusive", "P(A and B) = P(A)×P(B) for independent", "Without replacement: denominator decreases"],
                        "mistakes": ["Adding probabilities of non-exclusive events", "Not adjusting denominator for without-replacement"],
                        "tips": "Draw a tree diagram for multi-stage experiments. Label ALL branches.",
                    },
                ],
            },
        },

        # ─────────────────────────────────────────────────────────────────────
        # G3 ADDITIONAL MATHEMATICS
        # ─────────────────────────────────────────────────────────────────────
        "Additional Mathematics": {
            "Sec 3/4": {
                "Algebra": [
                    {
                        "title": "A1 · Quadratic Functions",
                        "outcomes": [
                            "Finding max/min by completing the square",
                            "Conditions for y=ax²+bx+c to be always positive or always negative",
                            "Using quadratic functions as models",
                        ],
                        "concepts": ["Completing the square: a(x+b/2a)²−(b²−4ac)/4a", "Always positive: a>0 and b²−4ac<0", "Always negative: a<0 and b²−4ac<0", "Vertex (h,k) from y=a(x−h)²+k"],
                        "mistakes": ["Sign error when completing the square", "Forgetting to divide b by 2a (not 2) when a≠1"],
                        "tips": "For always positive/negative, check BOTH the sign of a AND the discriminant (b²−4ac<0).",
                    },
                    {
                        "title": "A2 · Equations & Inequalities",
                        "outcomes": [
                            "Discriminant conditions: two real roots, equal roots, no real roots",
                            "Line intersects/tangent to/doesn't intersect a curve",
                            "Simultaneous equations (one linear, one non-linear) by substitution",
                            "Quadratic inequalities; solution on number line",
                        ],
                        "concepts": ["b²−4ac > 0: two roots; = 0: equal; < 0: no real roots", "Tangent: substitute linear into curve, set discriminant = 0", "Quadratic inequality: sketch parabola, read solution"],
                        "mistakes": ["For tangent condition, forgetting to set discriminant = 0 after substitution", "Inequality direction error: (x−a)(x−b)>0 gives x<a or x>b"],
                        "tips": "For tangent: substitute y=mx+c into curve equation, then discriminant of resulting quadratic = 0.",
                    },
                    {
                        "title": "A3 · Surds",
                        "outcomes": [
                            "Four operations on surds including rationalising the denominator",
                            "Solving equations involving surds",
                        ],
                        "concepts": ["√(ab) = √a·√b", "Rationalise: multiply by conjugate (a+√b)", "(a+√b)(a−√b) = a²−b", "Isolate surd then square both sides"],
                        "mistakes": ["√(a+b) ≠ √a+√b", "Extraneous solutions after squaring — always check"],
                        "tips": "After squaring to remove surd, always substitute back to check for extraneous solutions.",
                    },
                    {
                        "title": "A4 · Polynomials & Partial Fractions",
                        "outcomes": [
                            "Multiplication and division of polynomials",
                            "Remainder theorem and factor theorem; factorising cubics",
                            "Identities: a³±b³ = (a±b)(a²∓ab+b²)",
                            "Partial fractions: distinct linear, repeated linear, irreducible quadratic denominators",
                        ],
                        "concepts": ["Factor theorem: f(a)=0 ⟺ (x−a) is a factor", "Remainder theorem: f(a) = remainder when divided by (x−a)", "Partial fractions: cover-up or compare coefficients", "a³+b³=(a+b)(a²−ab+b²)"],
                        "mistakes": ["Wrong form for repeated linear factor: A/(ax+b) + B/(ax+b)²", "Sign errors in synthetic division"],
                        "tips": "For cubics: try ±(factors of constant) / (factors of leading coefficient) for rational roots.",
                    },
                    {
                        "title": "A5 · Binomial Theorem",
                        "outcomes": [
                            "Binomial Theorem for positive integer n",
                            "Notation n! and ⁿCᵣ",
                            "General term: ⁿCᵣ · aⁿ⁻ʳ · bʳ",
                        ],
                        "concepts": ["(a+b)ⁿ = Σ ⁿCᵣ aⁿ⁻ʳ bʳ", "ⁿCᵣ = n!/[r!(n−r)!]", "General term: T_{r+1} = ⁿCᵣ aⁿ⁻ʳ bʳ"],
                        "mistakes": ["r starts from 0, so Tᵣ₊₁ not Tᵣ", "Sign errors when b is negative"],
                        "tips": "To find a specific term, set up ⁿCᵣ aⁿ⁻ʳ bʳ and solve for r. Remember: T_{r+1}, not T_r.",
                    },
                    {
                        "title": "A6 · Exponential & Logarithmic Functions",
                        "outcomes": [
                            "Functions eˣ, aˣ, log_a x, ln x and their graphs",
                            "Laws of logarithms; equivalence of aʸ=x and log_a x=y",
                            "Change of base; simplifying and solving exponential/log equations",
                            "Using exponential/logarithmic functions as models",
                        ],
                        "concepts": ["log(AB)=logA+logB", "log(A/B)=logA−logB", "log(Aⁿ)=n logA", "Change of base: log_a b = log b / log a", "ln = log_e"],
                        "mistakes": ["log(A+B) ≠ logA+logB", "Forgetting domain: log requires positive argument", "Change of base: denominator is log of base, not argument"],
                        "tips": "Always check that argument of log is positive. For equations: take log of both sides or convert to index form.",
                    },
                ],
                "Geometry & Trigonometry": [
                    {
                        "title": "G1 · Trigonometric Functions, Identities & Equations",
                        "outcomes": [
                            "Six trig functions (sin, cos, tan, cosec, sec, cot) for any angle in degrees or radians",
                            "Principal values of sin⁻¹, cos⁻¹, tan⁻¹",
                            "Exact values for 30°, 45°, 60° (π/6, π/4, π/3)",
                            "Amplitude, period, symmetry of sin and cos",
                            "Graphs of y=a sin(bx+c)+d and similar",
                            "Trig identities: sin²+cos²=1, sec²=1+tan², cosec²=1+cot²",
                            "Compound angles: sin(A±B), cos(A±B), tan(A±B)",
                            "Double angle formulae: sin2A, cos2A, tan2A",
                            "R sin(θ±α) and R cos(θ±α) forms",
                            "Solving trig equations in a given interval",
                            "Proving trig identities",
                        ],
                        "concepts": ["tan A = sin A/cos A", "Amplitude = a, period = 360°/b (or 2π/b)", "ASTC quadrant signs", "R = √(a²+b²), α = tan⁻¹(b/a) for R-form"],
                        "mistakes": ["Forgetting all solutions in interval (not just principal value)", "Wrong period: period = 360°/b not 360°×b", "R-form: computing wrong angle α"],
                        "tips": "For trig equations: find principal value, then use ASTC/symmetry to find all solutions in given range.",
                    },
                    {
                        "title": "G2 · Coordinate Geometry of Circles",
                        "outcomes": [
                            "Circle equation (x−a)²+(y−b)²=r²",
                            "General form x²+y²+2gx+2fy+c=0; finding centre and radius",
                            "Transformation of y=axⁿ and y=kb* to linear form",
                        ],
                        "concepts": ["Centre (−g, −f), radius = √(g²+f²−c)", "Convert to standard form by completing the square", "Linearisation: take log of both sides"],
                        "mistakes": ["Sign error for centre: (−g, −f) not (g, f)", "Radius²=g²+f²−c (not g²+f²+c)"],
                        "tips": "Complete the square on both x and y terms to find centre and radius from general form.",
                    },
                    {
                        "title": "G3 · Proofs in Plane Geometry",
                        "outcomes": [
                            "Properties of parallel lines, perpendicular bisectors, angle bisectors, triangles, special quadrilaterals, circles",
                            "Congruent and similar triangles",
                            "Midpoint theorem",
                            "Tangent-chord theorem (alternate segment theorem)",
                        ],
                        "concepts": ["Alternate segment theorem: angle between tangent and chord = angle in alternate segment", "Midpoint theorem: line joining midpoints of two sides ∥ third side and half its length"],
                        "mistakes": ["Not stating which theorem or property is used", "Confusing alternate segment with alternate angles"],
                        "tips": "Structure proofs clearly: state what you know, apply theorem by name, conclude. Every step needs a reason.",
                    },
                ],
                "Calculus": [
                    {
                        "title": "C1 · Differentiation & Integration",
                        "outcomes": [
                            "Derivative as gradient of tangent; rate of change",
                            "Standard notations dy/dx, f'(x), d²y/dx²",
                            "Derivatives of xⁿ, sin x, cos x, tan x, eˣ, ln x; products, quotients",
                            "Chain rule",
                            "Increasing/decreasing functions; stationary points",
                            "Second derivative test (max/min); tangents, normals",
                            "Connected rates of change; optimisation",
                            "Integration as reverse of differentiation",
                            "Integrals of xⁿ, sin x, cos x, sec²x, eˣ; (ax+b) forms",
                            "Definite integral as area under curve",
                            "Areas bounded by curves and lines; areas below x-axis",
                            "Kinematics: displacement, velocity, acceleration",
                        ],
                        "concepts": ["d/dx(xⁿ) = nxⁿ⁻¹", "Product rule: (uv)' = u'v + uv'", "Quotient rule: (u/v)' = (u'v−uv')/v²", "Chain rule: dy/dx = dy/du × du/dx", "Stationary: dy/dx = 0", "Area = ∫ₐᵇ |f(x)| dx", "v = ds/dt, a = dv/dt"],
                        "mistakes": ["Forgetting +C for indefinite integrals", "Area below x-axis: must take absolute value", "Chain rule: forgetting to multiply by derivative of inner function"],
                        "tips": "For areas below x-axis, integrate then take absolute value. For optimisation: find dy/dx=0 then use second derivative to confirm max/min.",
                    },
                ],
            },
            "Sec 5": {
                "Algebra": [
                    {
                        "title": "A5 · Binomial Theorem (Sec 5)",
                        "outcomes": [
                            "Binomial Theorem for positive integer n; notation n!, ⁿCᵣ",
                            "General term T_{r+1} = ⁿCᵣ aⁿ⁻ʳ bʳ",
                        ],
                        "concepts": ["ⁿCᵣ = n!/[r!(n−r)!]", "Pascal's triangle coefficients"],
                        "mistakes": ["Off-by-one: T_{r+1} not T_r", "Forgetting sign when b is negative"],
                        "tips": "Write out the general term first, then solve for r to find a specific term.",
                    },
                    {
                        "title": "A6 · Exponential & Logarithmic Functions (Sec 5)",
                        "outcomes": [
                            "eˣ, aˣ, log_a x, ln x and their graphs; laws of logarithms",
                            "Equivalence of aʸ=x and log_a x=y; change of base",
                            "Solving equations; modelling with exponential/log functions",
                        ],
                        "concepts": ["Laws: log(AB), log(A/B), log(Aⁿ)", "Change of base: log_a b = lg b / lg a"],
                        "mistakes": ["log(A+B) ≠ logA+logB", "Not checking positive domain"],
                        "tips": "For exponential models (growth/decay): y=Ae^(kt). Take ln both sides to linearise.",
                    },
                ],
                "Geometry & Measurement": [
                    {
                        "title": "G2 · Coordinate Geometry — Linearisation (Sec 5)",
                        "outcomes": [
                            "Transformation of y=axⁿ and y=kb^x to linear form",
                            "Determining unknown constants from a straight-line graph",
                        ],
                        "concepts": ["y=axⁿ → log y = log a + n log x (plot log y vs log x)", "y=kb^x → log y = log k + x log b (plot log y vs x)"],
                        "mistakes": ["Forgetting to take log of both sides entirely", "Misidentifying gradient and intercept"],
                        "tips": "After linearising, clearly state: gradient = … corresponds to …, y-intercept = … corresponds to …",
                    },
                    {
                        "title": "G3 · Proofs in Plane Geometry (Sec 5)",
                        "outcomes": [
                            "All properties from G3 Mathematics plus alternate segment theorem",
                            "Midpoint theorem; tangent-chord theorem",
                        ],
                        "concepts": ["Alternate segment theorem", "Midpoint theorem"],
                        "mistakes": ["Incomplete proof: missing reason for each step"],
                        "tips": "Practice writing proofs column-style: Statement | Reason.",
                    },
                ],
                "Calculus": [
                    {
                        "title": "C1 · Extended Calculus (Sec 5)",
                        "outcomes": [
                            "Derivatives of sin x, cos x, tan x, eˣ, ln x (added for Sec 5)",
                            "Integration of sin x, cos x, sec²x, eˣ, 1/x; (ax+b) forms",
                            "Areas below x-axis",
                            "Kinematics: displacement, velocity, acceleration",
                        ],
                        "concepts": ["d/dx(sin x)=cos x, d/dx(cos x)=−sin x, d/dx(eˣ)=eˣ, d/dx(ln x)=1/x", "∫eˣ dx=eˣ+C, ∫sin x dx=−cos x+C, ∫cos x dx=sin x+C", "∫1/x dx=ln|x|+C"],
                        "mistakes": ["∫cos x = sin x (correct), not −sin x", "Area below x-axis: must consider sign"],
                        "tips": "For kinematics: v=ds/dt and a=dv/dt. Distance ≠ displacement when particle changes direction.",
                    },
                ],
            },
        },
    },

    # ═════════════════════════════════════════════════════════════════════════
    # G2 MATHEMATICS
    # ═════════════════════════════════════════════════════════════════════════
    "G2": {
        "Mathematics": {
            "Sec 1": {
                "Number & Algebra": [
                    {
                        "title": "N1 · Numbers & Their Operations",
                        "outcomes": [
                            "Primes, prime factorisation; HCF, LCM, squares, cubes, roots",
                            "Integers, rational numbers, real numbers and four operations",
                            "Calculator use; number line; <, >, ≤, ≥",
                            "Approximation and estimation (d.p. and s.f.)",
                        ],
                        "concepts": ["Prime factorisation", "HCF & LCM", "Rounding rules", "BODMAS"],
                        "mistakes": ["Rounding errors at s.f. boundaries", "Order of operations with mixed operations"],
                        "tips": "For significant figures, begin counting from the first non-zero digit.",
                    },
                    {
                        "title": "N2 · Ratio & Proportion",
                        "outcomes": [
                            "Comparison by ratio; relationship between ratio and fraction",
                            "Dividing a quantity in a given ratio; equivalent ratios; simplest form",
                            "Problems involving ratio",
                        ],
                        "concepts": ["Part:part and part:whole", "Equivalent ratios", "Dividing into parts"],
                        "mistakes": ["Forgetting to find total parts first when dividing"],
                        "tips": "Write ratios as fractions of the total to avoid mistakes.",
                    },
                    {
                        "title": "N3 · Percentage",
                        "outcomes": [
                            "Expressing % as fraction/decimal; one quantity as % of another",
                            "% increase/decrease; % point; reverse %",
                            "Problems involving percentages",
                        ],
                        "concepts": ["% change = change/original × 100", "Multiplier method for reverse %"],
                        "mistakes": ["Wrong base in reverse percentage", "Percentage point ≠ percentage change"],
                        "tips": "Reverse %: if final is 85%, original = final ÷ 0.85.",
                    },
                    {
                        "title": "N4 · Rate & Speed",
                        "outcomes": [
                            "Distance, time, speed relationships; writing speed in different units",
                            "Average speed, constant speed; unit conversion",
                            "Problems involving rate and speed",
                        ],
                        "concepts": ["Speed = D/T; T = D/S; D = S×T", "km/h to m/s: ÷ 3.6"],
                        "mistakes": ["Using average of two speeds instead of total D/total T"],
                        "tips": "Draw a D-T or S-T table for multi-stage journey problems.",
                    },
                    {
                        "title": "N5 · Algebraic Expressions & Formulae",
                        "outcomes": [
                            "Algebraic notation and evaluation; nth term",
                            "Addition/subtraction and simplification of linear expressions",
                        ],
                        "concepts": ["Like terms", "Distributive law", "Substitution"],
                        "mistakes": ["Sign errors expanding negative brackets"],
                        "tips": "Always multiply the sign outside the bracket by every term inside.",
                    },
                    {
                        "title": "N7 · Equations & Inequalities",
                        "outcomes": [
                            "Solving linear equations (integral coefficients)",
                            "Formulating linear equations to solve problems",
                        ],
                        "concepts": ["Balance method", "Define variable clearly"],
                        "mistakes": ["Arithmetic errors when moving terms"],
                        "tips": "Define your variable at the start: 'Let x = …'. Check your answer by substitution.",
                    },
                ],
                "Geometry & Measurement": [
                    {
                        "title": "G1 · Angles, Triangles & Polygons",
                        "outcomes": [
                            "Types of angles; vertically opposite, supplementary, complementary",
                            "Parallel lines: corresponding, alternate, co-interior angles",
                            "Properties of triangles",
                        ],
                        "concepts": ["Co-interior (C-angles) sum to 180°", "Alternate (Z-angles) equal", "Corresponding (F-angles) equal"],
                        "mistakes": ["Not stating reason in geometry working"],
                        "tips": "State your reason in brackets after each angle calculation.",
                    },
                    {
                        "title": "G5 · Mensuration",
                        "outcomes": [
                            "Area of parallelogram and trapezium; composite plane figures",
                            "Volume and surface area of prism and cylinder",
                            "Unit conversions: cm²↔m², cm³↔m³",
                        ],
                        "concepts": ["Trapezium area = ½(a+b)h", "Cylinder: V=πr²h, SA=2πr²+2πrh"],
                        "mistakes": ["Mixing up diameter and radius"],
                        "tips": "Draw a net for surface area questions to ensure you include all faces.",
                    },
                ],
                "Statistics & Probability": [
                    {
                        "title": "S1 · Data Handling & Analysis",
                        "outcomes": [
                            "Collecting, classifying and tabulating data",
                            "Bar graphs, pictograms, line graphs, pie charts",
                        ],
                        "concepts": ["Types of data", "Reading graph scales"],
                        "mistakes": ["Misreading pie chart angles", "Drawing bar graphs with unequal widths"],
                        "tips": "For pie charts: angles must sum to 360°. Always label your charts.",
                    },
                ],
            },

            "Sec 2": {
                "Number & Algebra": [
                    {
                        "title": "N2 · Map Scales & Proportion",
                        "outcomes": [
                            "Map scales (distance and area)",
                            "Direct and inverse proportion",
                        ],
                        "concepts": ["Linear scale k → area scale k²", "Direct: y=kx; inverse: y=k/x"],
                        "mistakes": ["Not squaring scale factor for area problems"],
                        "tips": "Always square for area, cube for volume when using scale factors.",
                    },
                    {
                        "title": "N5 · Algebraic Expressions (Sec 2)",
                        "outcomes": [
                            "Simplification with fractional coefficients",
                            "Expansion of product of two linear expressions",
                            "Identities (a±b)² and a²−b²",
                            "Factorisation of ax²+bx+c",
                            "Multiplication/division of algebraic fractions",
                            "Addition/subtraction of algebraic fractions",
                        ],
                        "concepts": ["(a+b)²=a²+2ab+b²", "(a−b)²=a²−2ab+b²", "a²−b²=(a+b)(a−b)", "Trial and error or ac-method for quadratic factorisation"],
                        "mistakes": ["Sign error in (a−b)²", "Cancelling terms (not factors) in fractions"],
                        "tips": "For factorising ax²+bx+c with a≠1: find two numbers that multiply to ac and add to b.",
                    },
                    {
                        "title": "N6 · Functions & Graphs",
                        "outcomes": [
                            "Cartesian coordinates; ordered pairs; linear functions",
                            "Gradient (positive/negative); graphs of linear functions",
                        ],
                        "concepts": ["y=ax+b; gradient=Δy/Δx", "y-intercept = b"],
                        "mistakes": ["Plotting points in wrong order (x,y) vs (y,x)"],
                        "tips": "Use a table of values with at least 3 points. Check gradient direction matches equation.",
                    },
                    {
                        "title": "N7 · Equations & Inequalities (Sec 2)",
                        "outcomes": [
                            "Linear equations with fractional coefficients",
                            "Solving linear inequalities; number line representation",
                            "Simple fractional equations reducible to linear",
                            "Simultaneous linear equations: substitution, elimination, graphical",
                            "Formulating equations to solve problems",
                        ],
                        "concepts": ["Multiply by LCM to clear fractions", "Flip inequality when multiplying/dividing by negative", "Elimination method"],
                        "mistakes": ["Not flipping inequality sign", "Forgetting to substitute back for second variable"],
                        "tips": "Always verify simultaneous equation solutions in BOTH original equations.",
                    },
                ],
                "Geometry & Measurement": [
                    {
                        "title": "G1 · Polygons & Construction (Sec 2)",
                        "outcomes": [
                            "Properties of special quadrilaterals and regular polygons",
                            "Angle sums of convex polygons",
                            "Construction with compasses, ruler, set squares, protractor",
                        ],
                        "concepts": ["Interior angle sum = (n−2)×180°", "Each interior angle of regular n-gon = (n−2)×180°/n", "Exterior angles sum to 360°"],
                        "mistakes": ["Using exterior angle formula for interior angles"],
                        "tips": "Regular polygon: all sides and angles equal. Use interior + exterior = 180° to find one from the other.",
                    },
                    {
                        "title": "G2 · Congruence & Similarity",
                        "outcomes": [
                            "Congruent and similar figures; properties of similar triangles/polygons",
                        ],
                        "concepts": ["Corresponding angles equal; corresponding sides proportional"],
                        "mistakes": ["Matching non-corresponding vertices"],
                        "tips": "Mark equal angles on the diagram before writing similarity statement.",
                    },
                    {
                        "title": "G4 · Pythagoras' Theorem",
                        "outcomes": [
                            "Pythagoras' theorem; right-angle identification from three sides",
                        ],
                        "concepts": ["a²+b²=c²", "Pythagorean triples: 3-4-5, 5-12-13"],
                        "mistakes": ["Not identifying hypotenuse correctly (longest side opposite right angle)"],
                        "tips": "The hypotenuse is always opposite the right angle and the longest side.",
                    },
                    {
                        "title": "G5 · Mensuration (Sec 2)",
                        "outcomes": [
                            "Volume and surface area of pyramid, cone and sphere",
                        ],
                        "concepts": ["V pyramid=⅓Bh", "V cone=⅓πr²h", "V sphere=(4/3)πr³", "SA sphere=4πr²", "CSA cone=πrl"],
                        "mistakes": ["l ≠ h for cone; l=√(r²+h²)"],
                        "tips": "Always find slant height l separately: l=√(r²+h²).",
                    },
                ],
                "Statistics & Probability": [
                    {
                        "title": "S1 · Statistics (Sec 2)",
                        "outcomes": [
                            "Dot diagrams, histograms, stem-and-leaf diagrams",
                            "Mean, mode, median; estimated mean for grouped data",
                        ],
                        "concepts": ["Mean for grouped = Σfx/Σf (x = midpoint)", "Back-to-back stem-and-leaf"],
                        "mistakes": ["Using class boundaries not midpoints for mean", "Not ordering data for median"],
                        "tips": "For estimated mean always use the midpoint of each class interval.",
                    },
                    {
                        "title": "S2 · Probability",
                        "outcomes": [
                            "Probability as measure of chance; single events; listing outcomes",
                        ],
                        "concepts": ["P(A) = favourable/total", "Systematic listing of outcomes"],
                        "mistakes": ["Missing outcomes when listing", "P > 1"],
                        "tips": "Use a possibility space diagram for two-event experiments.",
                    },
                ],
            },

            "Sec 3/4": {
                "Number & Algebra": [
                    {
                        "title": "N1 · Indices (Sec 3/4)",
                        "outcomes": [
                            "Standard form; positive, negative, zero, fractional indices; laws of indices",
                        ],
                        "concepts": ["Laws: multiply add, divide subtract, power multiply", "a^(1/n) = ⁿ√a"],
                        "mistakes": ["Standard form: A must be 1 ≤ A < 10", "Negative index ≠ negative number"],
                        "tips": "Simplify index expressions step by step, applying one law at a time.",
                    },
                    {
                        "title": "N5 · Algebraic Expressions (Sec 3/4)",
                        "outcomes": [
                            "Factorisation of ax+bx+kay+kby (grouping)",
                            "Expansion of products; changing subject of formula",
                            "Addition/subtraction of fractions with linear/quadratic denominators",
                        ],
                        "concepts": ["Factorisation by grouping", "LCM of denominators", "Making subject: isolate then rearrange"],
                        "mistakes": ["Sign error when taking subject across division", "Missing negative in changing subject involving squares"],
                        "tips": "For changing subject involving square root: isolate the root first, then square both sides.",
                    },
                    {
                        "title": "N6 · Functions & Graphs (Sec 3/4)",
                        "outcomes": [
                            "Quadratic functions and their graphs (max/min, symmetry)",
                            "Power functions y=axⁿ (n=−2,−1,0,1,2,3)",
                            "Exponential functions y=kaˣ",
                            "Gradient estimation by tangent",
                        ],
                        "concepts": ["y=a(x−h)²+k: vertex (h,k)", "Exponential growth (a>1) and decay (0<a<1)"],
                        "mistakes": ["Confusing shape of y=1/x and y=1/x²"],
                        "tips": "Sketch the shape of each function type. Label key points: intercepts, asymptotes, vertex.",
                    },
                    {
                        "title": "N7 · Equations & Inequalities (Sec 3/4)",
                        "outcomes": [
                            "Quadratic equations: factorisation, formula, completing the square, graphical",
                            "Fractional equations reducible to quadratic",
                            "Formulating quadratic equations for word problems",
                        ],
                        "concepts": ["b²−4ac: discriminant", "Quadratic formula", "Completing the square"],
                        "mistakes": ["Not setting to zero before factorising", "Sign error in quadratic formula"],
                        "tips": "For word problems: reject physically impossible solutions (negative lengths, negative time).",
                    },
                ],
                "Geometry & Measurement": [
                    {
                        "title": "G2 · Congruence & Similarity (Sec 3/4)",
                        "outcomes": [
                            "Scale drawings; perpendicular/angle bisectors",
                            "Proving congruence/similarity; area and volume ratios",
                        ],
                        "concepts": ["Area ratio = k²; volume ratio = k³"],
                        "mistakes": ["Using length ratio for area problems"],
                        "tips": "Always state the condition (SSS/SAS etc.) when proving congruence or similarity.",
                    },
                    {
                        "title": "G3 · Properties of Circles",
                        "outcomes": [
                            "Symmetry properties: equal chords, perpendicular bisector, equal tangents",
                            "Angle properties: angle in semicircle, at centre, same segment, cyclic quad, tangent-radius",
                        ],
                        "concepts": ["Cyclic quad: opposite angles = 180°", "Angle at centre = 2× circumference", "Tangent ⊥ radius"],
                        "mistakes": ["Not quoting the theorem by name", "Confusing 'same segment' with 'same arc'"],
                        "tips": "Quote the full theorem name as your reason: e.g. 'angles in the same segment are equal'.",
                    },
                    {
                        "title": "G4 · Trigonometry (Sec 3/4)",
                        "outcomes": [
                            "Sine/cosine for obtuse angles; area = ½ab sin C",
                            "Sine rule and cosine rule; 2D and 3D problems; bearings",
                        ],
                        "concepts": ["Use cosine rule for SAS or SSS", "Use sine rule for AAS or ASS (ambiguous)"],
                        "mistakes": ["Bearing: forgetting 3-digit clockwise from North", "Not drawing North lines at each station"],
                        "tips": "Always draw a diagram for bearing problems. Mark all North lines and bearing angles.",
                    },
                    {
                        "title": "G5 · Mensuration (Sec 3/4)",
                        "outcomes": [
                            "Arc length and sector area (fractions of circle)",
                            "Area of segment; radian measure",
                        ],
                        "concepts": ["Arc = (θ/360)×2πr or rθ", "Sector area = (θ/360)×πr² or ½r²θ", "Segment = sector − triangle"],
                        "mistakes": ["Degrees vs radians mix-up", "Segment area uses minus, not plus"],
                        "tips": "State clearly whether your angle is in degrees or radians before using a formula.",
                    },
                    {
                        "title": "G6 · Coordinate Geometry",
                        "outcomes": [
                            "Gradient, length, equation y=mx+c; geometric problems",
                        ],
                        "concepts": ["Perpendicular: m₁×m₂=−1", "Midpoint formula"],
                        "mistakes": ["Inverting gradient fraction"],
                        "tips": "Perpendicular bisector: use midpoint as point, perpendicular gradient as slope.",
                    },
                ],
                "Statistics & Probability": [
                    {
                        "title": "S1 · Statistics (Sec 3/4)",
                        "outcomes": [
                            "Quartiles, percentiles; range, IQR, standard deviation",
                            "Cumulative frequency diagrams; box-and-whisker plots",
                            "Comparing data sets using mean and SD",
                        ],
                        "concepts": ["IQR=Q3−Q1", "CF: read at n/2 for median, n/4 for Q1, 3n/4 for Q3"],
                        "mistakes": ["Reading CF at n instead of n/2 for median"],
                        "tips": "Use dotted horizontal and vertical lines when reading values from CF curves.",
                    },
                    {
                        "title": "S2 · Probability (Sec 3/4)",
                        "outcomes": [
                            "Combined events; tree diagrams and possibility diagrams",
                            "Addition (mutually exclusive) and multiplication (independent) rules",
                        ],
                        "concepts": ["P(A and B)=P(A)×P(B) independent", "Without replacement: adjust denominator"],
                        "mistakes": ["Without-replacement: not reducing total"],
                        "tips": "Label every branch of your tree diagram with a probability. Probabilities along each path multiply.",
                    },
                ],
            },

            "Sec 5": {
                "Number & Algebra": [
                    {
                        "title": "N6 · Sketching Quadratics (Sec 5)",
                        "outcomes": [
                            "Sketching y=(x−p)²+q, y=−(x−p)²+q, y=(x−a)(x−b), y=−(x−a)(x−b)",
                        ],
                        "concepts": ["Vertex from completed square form", "Roots from factored form", "Reflection in x-axis when coefficient negative"],
                        "mistakes": ["Wrong sign for vertex from y=(x−p)²+q"],
                        "tips": "Mark vertex, y-intercept and x-intercepts (if any) on your sketch.",
                    },
                    {
                        "title": "N7 · Linear Inequalities (Sec 5)",
                        "outcomes": [
                            "Solving linear inequalities (including simultaneous) in one variable; number line",
                        ],
                        "concepts": ["Flip sign multiplying/dividing by negative", "Intersection for simultaneous inequalities"],
                        "mistakes": ["Including values outside the intersection for 'and' inequalities"],
                        "tips": "For simultaneous inequalities, find each solution set first, then find the overlap (intersection).",
                    },
                    {
                        "title": "N8 · Set Language & Notation (Sec 5)",
                        "outcomes": ["Set notation, union, intersection, Venn diagrams"],
                        "concepts": ["A∪B, A∩B, A', ∅, ξ", "Venn diagrams: regions for A only, B only, both, neither"],
                        "mistakes": ["Double-counting the intersection region"],
                        "tips": "Fill in the intersection first when completing a Venn diagram.",
                    },
                    {
                        "title": "N9 · Matrices (Sec 5)",
                        "outcomes": ["Matrix display, scalar multiplication, addition, subtraction, multiplication"],
                        "concepts": ["(m×n)×(n×p)=(m×p)", "AB ≠ BA in general"],
                        "mistakes": ["Multiplying incompatible matrices"],
                        "tips": "Always check dimensions before multiplying: inner values must match.",
                    },
                ],
                "Geometry & Measurement": [
                    {
                        "title": "G2 · Similar Figures & Vectors (Sec 5)",
                        "outcomes": [
                            "Congruence/similarity conditions; area and volume ratios",
                            "Vectors: notation, directed line segments, position vectors, magnitude",
                            "Sum/difference of vectors; scalar multiplication; geometric problems",
                        ],
                        "concepts": ["Area ratio=k²; volume ratio=k³", "AB⃗=b−a (position vectors)", "Parallel: one is scalar multiple"],
                        "mistakes": ["Area vs volume ratio confusion"],
                        "tips": "For vector geometry: express all vectors in terms of given base vectors before solving.",
                    },
                ],
            },
        },

        # ─────────────────────────────────────────────────────────────────────
        # G2 ADDITIONAL MATHEMATICS
        # ─────────────────────────────────────────────────────────────────────
        "Additional Mathematics": {
            "Sec 3/4": {
                "Algebra": [
                    {
                        "title": "A1 · Quadratic Functions",
                        "outcomes": [
                            "Max/min by completing the square",
                            "Conditions for y=ax²+bx+c always positive/negative",
                            "Quadratic models",
                        ],
                        "concepts": ["Completing the square", "Always positive: a>0 and discriminant<0", "Vertex form"],
                        "mistakes": ["Completing the square when a≠1: factor out a first"],
                        "tips": "When a≠1, factor out a from the x² and x terms before completing the square.",
                    },
                    {
                        "title": "A2 · Equations & Inequalities",
                        "outcomes": [
                            "Discriminant conditions; line and curve intersections",
                            "Simultaneous equations (one linear, one non-linear)",
                            "Quadratic inequalities; number line",
                        ],
                        "concepts": ["Tangent condition: discriminant=0", "Quadratic inequality: sketch to find solution"],
                        "mistakes": ["Not substituting correctly before finding discriminant"],
                        "tips": "For intersection problems: substitute and rearrange to standard quadratic form, then use discriminant.",
                    },
                    {
                        "title": "A3 · Surds",
                        "outcomes": ["Four operations; rationalising denominator; surd equations"],
                        "concepts": ["Rationalise with conjugate", "Isolate surd then square"],
                        "mistakes": ["Extraneous solutions when squaring — always check"],
                        "tips": "After squaring, always check solutions in the original equation.",
                    },
                    {
                        "title": "A4 · Polynomials & Partial Fractions",
                        "outcomes": [
                            "Polynomial operations; remainder and factor theorems; cubic factorisation",
                            "a³±b³ identities; partial fractions",
                        ],
                        "concepts": ["Factor theorem", "Partial fractions forms", "Synthetic division"],
                        "mistakes": ["Wrong partial fraction form for repeated factor"],
                        "tips": "G2 A-Math: same polynomial content as G3 but no binomial/logarithm topics at Sec 3/4.",
                    },
                ],
                "Geometry & Trigonometry": [
                    {
                        "title": "G1 · Trigonometric Functions, Identities & Equations",
                        "outcomes": [
                            "Six trig functions; principal values; exact values for 30°,45°,60°",
                            "Amplitude, period; graphs of y=a sin(bx+c)+d type",
                            "Identities: Pythagorean, compound angle, double angle, R-form",
                            "Solving trig equations in a given interval; proving identities",
                        ],
                        "concepts": ["sin²+cos²=1; sec²=1+tan²; cosec²=1+cot²", "R-form: R=√(a²+b²)", "ASTC for signs in each quadrant"],
                        "mistakes": ["Period = 360°/b not 360°×b", "Missing solutions in the given interval"],
                        "tips": "Draw the ASTC diagram. Find all solutions in the given interval, not just the principal value.",
                    },
                    {
                        "title": "G2 · Coordinate Geometry of Circles",
                        "outcomes": [
                            "Circle equations: standard and general form",
                            "Centre and radius from general form",
                        ],
                        "concepts": ["(x−a)²+(y−b)²=r²", "Centre=(−g,−f), r=√(g²+f²−c)"],
                        "mistakes": ["Centre sign: (−g,−f) not (g,f)"],
                        "tips": "Complete the square on both x and y groups to convert general form to standard form.",
                    },
                ],
                "Calculus": [
                    {
                        "title": "C1 · Differentiation & Integration (G2 A-Math)",
                        "outcomes": [
                            "Derivative as gradient/rate; standard notations",
                            "Derivatives of xⁿ (any rational n); products, quotients; chain rule",
                            "Increasing/decreasing; stationary points; second derivative test",
                            "Tangents, normals, connected rates, optimisation",
                            "Integration of xⁿ (n≠−1); (ax+b)ⁿ forms",
                            "Definite integrals; areas bounded by curve and lines",
                        ],
                        "concepts": ["d/dx(xⁿ)=nxⁿ⁻¹", "∫xⁿ dx = xⁿ⁺¹/(n+1)+C (n≠−1)", "Area = ∫ₐᵇ f(x)dx"],
                        "mistakes": ["Forgetting +C", "Area: must be positive — use |∫| if below x-axis is not in scope here"],
                        "tips": "G2 A-Math scope: xⁿ only (no trig/exp/log differentiation at Sec 3/4 — those are added at Sec 5).",
                    },
                ],
            },
            "Sec 5": {
                "Calculus": [
                    {
                        "title": "C1 · Extended Calculus (G2 A-Math Sec 5)",
                        "outcomes": [
                            "Derivatives and integrals of sin x, cos x, tan x, eˣ, ln x",
                            "Integration of xⁿ including n=−1 (→ ln|x|); sin, cos, sec², eˣ; (ax+b) forms",
                            "Areas below x-axis",
                            "Kinematics: displacement, velocity, acceleration",
                        ],
                        "concepts": ["∫1/x dx = ln|x|+C", "d/dx(ln x)=1/x", "v=ds/dt, a=dv/dt"],
                        "mistakes": ["∫cos x = sin x (not −sin x)", "Distance = ∫|v| dt, not ∫v dt when direction changes"],
                        "tips": "For kinematics: particle changes direction when v=0. Total distance ≠ |displacement|.",
                    },
                ],
                "Algebra": [
                    {
                        "title": "A5 · Binomial Theorem (G2 A-Math Sec 5)",
                        "outcomes": ["Binomial Theorem for positive integer n; general term"],
                        "concepts": ["T_{r+1} = ⁿCᵣ aⁿ⁻ʳ bʳ"],
                        "mistakes": ["Off-by-one for term number"],
                        "tips": "Write the general term, then equate powers to find r for a specific term.",
                    },
                    {
                        "title": "A6 · Exponential & Logarithmic Functions (G2 A-Math Sec 5)",
                        "outcomes": ["eˣ, aˣ, log_a x, ln x; laws; change of base; solving equations; models"],
                        "concepts": ["Laws of logs; change of base"],
                        "mistakes": ["log(A+B) ≠ logA+logB"],
                        "tips": "For modelling: y=Ae^(kt). Take ln both sides: ln y = ln A + kt. This is linear in t.",
                    },
                ],
                "Geometry & Measurement": [
                    {
                        "title": "G2 · Linearisation (G2 A-Math Sec 5)",
                        "outcomes": ["Transform y=axⁿ and y=kb^x to linear form; determine constants from graph"],
                        "concepts": ["log y = log a + n log x (plot log y vs log x)", "log y = log k + x log b (plot log y vs x)"],
                        "mistakes": ["Misidentifying which is gradient vs intercept"],
                        "tips": "State explicitly: gradient = …, y-intercept = … and what each corresponds to in the original formula.",
                    },
                    {
                        "title": "G3 · Proofs in Plane Geometry (G2 A-Math Sec 5)",
                        "outcomes": ["Circle/triangle properties; congruent/similar triangles; midpoint theorem; alternate segment theorem"],
                        "concepts": ["Alternate segment theorem", "Midpoint theorem"],
                        "mistakes": ["Missing reasons in proof steps"],
                        "tips": "Use a two-column format: Statement | Reason. Every statement needs a reason.",
                    },
                ],
            },
        },
    },
}

# ── Formula sheet ──────────────────────────────────────────────────────────────

FORMULA_SHEET = {
    "Algebra": [
        ("Quadratic formula", "x = [−b ± √(b²−4ac)] / 2a"),
        ("Discriminant", "b²−4ac:  >0 two roots,  =0 one root,  <0 no real roots"),
        ("Sum of roots", "α + β = −b/a"),
        ("Product of roots", "αβ = c/a"),
        ("Difference of two squares", "a² − b² = (a+b)(a−b)"),
        ("Perfect square (plus)", "(a+b)² = a² + 2ab + b²"),
        ("Perfect square (minus)", "(a−b)² = a² − 2ab + b²"),
        ("Sum of cubes", "a³ + b³ = (a+b)(a² − ab + b²)"),
        ("Difference of cubes", "a³ − b³ = (a−b)(a² + ab + b²)"),
        ("Laws of indices", "aᵐ·aⁿ=aᵐ⁺ⁿ;  aᵐ÷aⁿ=aᵐ⁻ⁿ;  (aᵐ)ⁿ=aᵐⁿ;  a⁰=1;  a⁻ⁿ=1/aⁿ;  a^(1/n)=ⁿ√a"),
        ("Logarithm laws", "log(AB)=logA+logB;  log(A/B)=logA−logB;  log(Aⁿ)=n·logA"),
        ("Change of base", "log_a b = log b / log a"),
        ("Binomial general term", "T_{r+1} = ⁿCᵣ · aⁿ⁻ʳ · bʳ"),
        ("AP nth term", "aₙ = a + (n−1)d"),
        ("AP sum", "Sₙ = n/2 · (2a + (n−1)d)"),
        ("GP nth term", "aₙ = arⁿ⁻¹"),
        ("GP sum", "Sₙ = a(1−rⁿ)/(1−r)"),
        ("GP sum to infinity", "S∞ = a/(1−r),  |r|<1"),
    ],
    "Geometry & Trigonometry": [
        ("Pythagoras", "a² + b² = c²  (c = hypotenuse)"),
        ("Sine rule", "a/sin A = b/sin B = c/sin C"),
        ("Cosine rule", "a² = b² + c² − 2bc cos A"),
        ("Area of triangle", "½ab sin C"),
        ("Arc length (degrees)", "(θ/360°) × 2πr"),
        ("Arc length (radians)", "rθ"),
        ("Sector area (degrees)", "(θ/360°) × πr²"),
        ("Sector area (radians)", "½r²θ"),
        ("Volume of pyramid", "⅓ × base area × h"),
        ("Volume of cone", "⅓πr²h"),
        ("Volume of sphere", "(4/3)πr³"),
        ("Surface area of sphere", "4πr²"),
        ("Curved SA of cone", "πrl  (l = slant height = √(r²+h²))"),
        ("Gradient", "(y₂−y₁) / (x₂−x₁)"),
        ("Distance", "√[(x₂−x₁)² + (y₂−y₁)²]"),
        ("Midpoint", "((x₁+x₂)/2 ,  (y₁+y₂)/2)"),
        ("Circle (standard form)", "(x−a)² + (y−b)² = r²"),
        ("Circle (general form)", "x²+y²+2gx+2fy+c=0;  centre=(−g,−f),  r=√(g²+f²−c)"),
    ],
    "Trigonometric Identities": [
        ("Pythagorean identity", "sin²A + cos²A = 1"),
        ("Secant identity", "sec²A = 1 + tan²A"),
        ("Cosecant identity", "cosec²A = 1 + cot²A"),
        ("Compound angle sin", "sin(A±B) = sinA cosB ± cosA sinB"),
        ("Compound angle cos", "cos(A±B) = cosA cosB ∓ sinA sinB"),
        ("Compound angle tan", "tan(A±B) = (tanA ± tanB)/(1 ∓ tanA tanB)"),
        ("Double angle sin", "sin 2A = 2 sinA cosA"),
        ("Double angle cos", "cos 2A = cos²A − sin²A = 2cos²A−1 = 1−2sin²A"),
        ("Double angle tan", "tan 2A = 2tanA/(1−tan²A)"),
        ("R-form", "a sinθ ± b cosθ = R sin(θ ± α),  R=√(a²+b²),  α=tan⁻¹(b/a)"),
    ],
    "Calculus": [
        ("Derivative of xⁿ", "d/dx(xⁿ) = nxⁿ⁻¹"),
        ("Derivative of eˣ", "d/dx(eˣ) = eˣ"),
        ("Derivative of ln x", "d/dx(ln x) = 1/x"),
        ("Derivative of sin x", "d/dx(sin x) = cos x"),
        ("Derivative of cos x", "d/dx(cos x) = −sin x"),
        ("Derivative of tan x", "d/dx(tan x) = sec²x"),
        ("Product rule", "(uv)' = u'v + uv'"),
        ("Quotient rule", "(u/v)' = (u'v − uv') / v²"),
        ("Chain rule", "dy/dx = dy/du × du/dx"),
        ("Integral of xⁿ", "∫xⁿ dx = xⁿ⁺¹/(n+1) + C  (n ≠ −1)"),
        ("Integral of 1/x", "∫1/x dx = ln|x| + C"),
        ("Integral of eˣ", "∫eˣ dx = eˣ + C"),
        ("Integral of sin x", "∫sin x dx = −cos x + C"),
        ("Integral of cos x", "∫cos x dx = sin x + C"),
        ("Integral of sec²x", "∫sec²x dx = tan x + C"),
        ("Kinematics", "v = ds/dt;  a = dv/dt = d²s/dt²;  s = ∫v dt"),
    ],
    "Statistics": [
        ("Estimated mean (grouped)", "Σfx / Σf  (x = class midpoint)"),
        ("IQR", "Q3 − Q1"),
        ("Probability", "P(A) = number of favourable outcomes / total"),
        ("Complement", "P(A') = 1 − P(A)"),
        ("Addition (mutually exclusive)", "P(A or B) = P(A) + P(B)"),
        ("Multiplication (independent)", "P(A and B) = P(A) × P(B)"),
        ("Permutation", "nPr = n! / (n−r)!"),
        ("Combination", "nCr = n! / [r!(n−r)!]"),
    ],
}
