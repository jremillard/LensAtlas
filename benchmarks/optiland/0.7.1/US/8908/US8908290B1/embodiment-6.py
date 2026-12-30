"""Miniature camera lens, 6 elements, 2.79 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.2885, -0.077139, 0.1088, -0.4356, 0.010898, 0.7426, -1.0028),
    3: (-0.82166, -0.35815, 0.45328, -2.1343, 4.6724, -7.1562, 4.7918),
    4: (-4.1491, -0.1591, 0.36786, -1.9921, 4.6092, -7.2859, 4.6681),
    5: (-4.6094, -0.055275, -0.011531, -0.081457, -0.48998, 0.96919, -0.63861),
    6: (-2.1551, -0.16211, 0.050082, -0.24948, -0.42011, 1.1424, -0.60084),
    7: (4.1469, -0.037936, -0.43853, 1.0189, -1.3052, 0.49712, 0.14849),
    8: (-1.2622, 0.989, -4.2342, 10.393, -13.901, 9.5379, -2.6377),
    9: (-1.3363, 0.21063, -0.92367, 1.7968, -1.6058, 0.69365, -0.11787),
    10: (-14.102, 0.045205, -0.038104, 0.012458, -0.0068848, 0.0024338, -0.00038501),
    11: (-5.738, 0.21327, -0.14776, 0.047264, -0.0048046, -0.00085504, 0.00016581),
    12: (-3.8479, -0.16121, -0.016901, 0.046369, -0.01612, 0.0023342, -0.00012658),
    13: (-2.9169, -0.15899, 0.053118, -0.0072418, -0.00044395, 0.00021877, -1.61e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.073, None),  # 1
    (2.026, 0.278, 1.544),
    (2.147, 0.1, None),
    (1.419, 0.275, 1.544),
    (1.921, 0.182, None),  # 5
    (5.451, 0.56, 1.544),
    (-2.482, 0.313, None),
    (-0.516, 0.26, 1.64),
    (-1.138, 0.05, None),
    (1.527, 0.608, 1.544),  # 10
    (-2.683, 0.05, None),
    (1.056, 0.352, 1.544),
    (0.748, 0.6, None),
    (INF, 0.25, 1.517),
    (INF, 0.484, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8908290B1/embodiment-6")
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
