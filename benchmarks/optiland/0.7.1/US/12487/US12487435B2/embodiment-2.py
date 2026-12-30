"""Wide-angle lens, 5 elements, 3 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.82076, 0.026084, 1.9388, -19.227, 132.14, -653.46, 2220.8, -4807.0, 5797.8, -2959.5),
    3: (-95.608, 0.36235, -4.8791, 43.276, -290.22, 1229.9, -3189.2, 4816.6, -3845.4, 1316.5),
    4: (100.04, -0.054675, 1.7821, -22.844, 205.56, -1192.9, 4529.6, -10725.0, 14262.0, -7997.4),
    5: (35.607, 0.060494, 4.85, -62.069, 506.23, -2387.6, 6386.3, -8359.4, 2220.4, 3579.0),
    6: (35.457, -0.16673, -2.3091, 29.439, -200.19, 689.82, -552.44, -3753.1, 11736.0, -10577.0),
    7: (6.888, -0.2396, 0.038865, -0.64364, 6.187, -22.56, 46.095, -49.61, 23.182, -2.7019),
    8: (0.90068, -0.14428, 0.0027951, 0.047068, 0.24178, -0.32285, 0.15835, -0.037077, 0.0051293, -0.00055886),
    9: (-2.688, -0.042948, -0.20548, 0.51707, -0.42332, 0.2083, -0.11181, 0.057917, -0.017005, 0.0019503),
    10: (-10.994, -0.20517, 0.19702, -0.064885, -0.011911, 0.019052, -0.0077133, 0.0016209, -0.00018026, 8.4122e-06),
    11: (-28.092, -0.079596, -0.0029179, 0.051111, -0.053516, 0.028983, -0.0092631, 0.0017434, -0.00017768, 7.5381e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.2, None),  # 1
    (0.943, 0.362, 1.545),
    (2.991, 0.038, None),
    (66.002, 0.2, 1.671),
    (7.097, 0.267, None),  # 5
    (-3.615, 0.206, 1.661),
    (-4.729, 0.299, None),
    (-2.809, 0.614, 1.545),
    (-0.832, 0.296, None),
    (-1.418, 0.268, 1.545),  # 10
    (2.119, 0.424, None),
    (INF, 0.145, 1.517),
    (INF, 0.3, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12487435B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
