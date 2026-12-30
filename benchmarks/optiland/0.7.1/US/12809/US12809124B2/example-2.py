"""Zoom lens, 7 elements, 11.2 to 27.499 mm, f/3.27 to 3.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.56  # no value depends on it

POSITIONS = {  # d6, d10, d15, d17
    1: (1.5949, 7.1424, 6.01695, 5.16455),
    2: (4.8161, 3.9212, 4.17129, 7.01043),
    3: (8.0373, 0.7, 1.87675, 9.3048),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.34792, -0.0003390915, -2.210576e-05, -1.690132e-06, 9.416985e-09),
}  # fmt: skip


def rows(d6, d10, d15, d17):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (12.533, 1.2, 1.6779),  # 1
        (INF, 2.8, 1.5168),
        (INF, 2.8, 1.5168),
        (INF, 0.1, None),
        (11.97, 0.5, 1.94594),  # 5
        (7.817, d6, None),
        (-8.699, 0.5, 1.6779),
        (6.437, 0.1, None),
        (6.818, 0.8, 1.94594),
        (11.409, d10, None),  # 10
        (INF, 0.1, None),
        (5.276, 1.1, 1.6779),
        (-31.912, 0.1, None),
        (6.684, 0.4, 1.94594),
        (4.442, d15, None),  # 15
        (4.593, 3.271, 1.5312),
        (5.961, d17, None),
        (INF, 0.21, 1.5168),
        (INF, 0.1, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12809124B2/example-2")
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
