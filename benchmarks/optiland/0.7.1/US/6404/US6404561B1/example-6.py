"""Zoom lens, 11 elements, 5.3 to 50.1 mm, f/2.68 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d10, d14, d18, d20
    1: (0.7, 26.404, 7.03, 1.341, 8.213529),
    2: (13.461, 13.643, 4.412, 3.96, 8.211738),
    3: (26.604, 0.5, 0.8, 7.572, 8.16975),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -3.092e-06, -1.5275e-06, 1.3017e-07, -3.6324e-09),
    10: (0.0, -9.2062e-05, -1.0571e-06, 4.0713e-08, -8.7049e-10),
    17: (0.0, 0.00030299, -1.3575e-05, -5.1291e-07, 1.6304e-08),
    18: (0.0, 0.0010542, 1.027e-05, -1.1812e-06, 5.9254e-08),
}  # fmt: skip


def rows(d5, d10, d14, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (52.184, 0.8, 1.84666),  # 1
        (31.633, 4.921, 1.4931),
        (737.681, 0.1, None),
        (29.287, 3.401, 1.7545),
        (76.097, d5, None),  # 5
        (67.989, 0.9, 1.7545),
        (6.835, 4.527, None),
        (-63.145, 0.8, 1.63854),
        (12.522, 2.492, 1.84666),
        (70.342, d10, None),  # 10
        (INF, 1.0, None),
        (32.48, 2.226, 1.58267),
        (-14.911, 0.8, 1.84666),
        (-40.873, d14, None),
        (7.288, 6.052, 1.58267),  # 15
        (-14.17, 0.108, None),
        (-19.169, 1.201, 1.84666),
        (24.411, d18, None),
        (INF, 3.0, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6404561B1/example-6")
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
