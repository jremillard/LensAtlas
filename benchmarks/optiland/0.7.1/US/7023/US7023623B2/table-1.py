"""Zoom lens, 7 elements, 5.815 to 17.416 mm, f/2.8 to 5.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (14.738, 3.992, 2.812, 1.130343),
    2: (6.884, 10.664, 1.508, 1.113052),
    3: (1.3, 18.939, 1.304, 1.095567),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.796896, 1.25832e-06, 1.19237e-06, -5.76048e-08, 1.06614e-09),
    6: (-0.144654, -0.000220926, -4.46557e-06, 1.48953e-07, -1.17063e-08),
    14: (0.0, 0.000169331, -1.68788e-05, 6.28843e-07, -8.52576e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (220.428, 1.5, 1.75016),  # 1
        (5.89, 2.999, None),
        (12.359, 1.63, 1.84666),
        (31.007, d4, None),
        (INF, 0.9, None),  # 5
        (6.43, 1.68, 1.80431),
        (130.545, 0.237, None),
        (10.586, 1.7, 1.62299),
        (-96.073, 0.7, 1.84666),
        (4.534, 0.688, None),  # 10
        (49.92, 1.2, 1.8061),
        (-23.629, d12, None),
        (14.222, 1.9, 1.51459),
        (-38.157, d14, None),
        (INF, 2.3, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7023623B2/table-1")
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
