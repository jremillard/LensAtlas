"""Wide-angle lens, 6 elements, 1.061 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.053  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.06858, -0.01517, 0.00025965, 0.00011129),
    4: (0.0, 0.12726, 0.066065, 0.045096, -0.094319),
    5: (0.0, 0.024404, -0.0035869, 0.0054973, -0.016654),
    6: (0.0, 0.061061, -0.025347, -0.02674, 0.019365),
    8: (0.0, 0.049856, -0.13287, 0.14035, -0.28293),
    9: (0.0, 0.13393, -0.058046, 0.011016, 0.018014),
    10: (0.0, -0.13314, -0.014061, 0.029945, -0.024003),
    11: (0.0, -0.21252, 0.092328, -0.035026, 0.0047523),
    12: (0.0, -0.015568, -0.0020091, 0.0022501, -0.00054918),
    13: (0.0, 0.060002, 0.034173, -0.011294, 0.0016704),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.33, 1.3, 1.589),  # 1
    (3.5, 2.046, None),
    (1000.0, 0.75, 1.544),
    (1.257, 1.148, None),
    (100.0, 1.1, 1.64),  # 5
    (-2.746, 0.2, None),
    (INF, 0.1, None),
    (9.831, 1.2, 1.544),
    (-1.128, 0.2, None),
    (-3.089, 0.6, 1.64),  # 10
    (1.774, 0.2, None),
    (2.278, 1.45, 1.544),
    (-1.881, 0.682, None),
    (INF, 0.7, 1.5168),
    (INF, 0.3, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10877251B2/table-7")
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
