"""Zoom lens, 14 elements, 1 to 16.08 mm, f/1.65 to 2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d20, d31
    1: (0.16, 7.04, 3.36, 0.932411),
    2: (5.41, 1.8, 2.28, 2.004955),
    3: (6.89, 0.32, 3.35, 0.920459),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (1.70065, -0.00371689, 0.000129974, -7.319e-05, 1.194e-05),
    21: (9.54122, -0.00184461, -8.80745e-05, 2.61881e-05, -4.30759e-06),
}  # fmt: skip


def rows(d5, d13, d20, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (14.556, 0.3, 1.84666),  # 1
        (7.387, 0.99, 1.603112),
        (-66.855, 0.04, None),
        (6.636, 0.57, 1.696797),
        (17.133, d5, None),  # 5
        (7.155, 0.16, 1.882997),
        (1.6, 0.65, None),
        (-5.391, 0.14, 1.882997),
        (8.731, 0.11, None),
        (3.271, 0.58, 1.84666),  # 10
        (-5.348, 0.06, None),
        (-3.464, 0.14, 1.772499),
        (21.334, d13, None),
        (INF, 0.54, None),
        (-6.457, 0.14, 1.772499),  # 15
        (4.445, 0.42, 1.84666),
        (60.0, 0.51, None),
        (7.173, 0.85, 1.583126),
        (-3.304, 0.17, 1.84666),
        (-5.362, d20, None),  # 20
        (10.013, 0.53, 1.583126),
        (-14.51, 0.03, None),
        (4.83, 0.18, 1.84666),
        (2.832, 0.92, 1.48749),
        (-10.073, 0.35, None),  # 25
        (INF, 0.35, 1.51638),
        (INF, 0.71, None),
        (INF, 0.24, 1.55),
        (INF, 3.54, 1.58913),
        (INF, 0.42, 1.52),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6226130B1/example-3")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
