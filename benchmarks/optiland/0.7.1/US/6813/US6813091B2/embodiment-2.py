"""Zoom lens, 8 elements, 1 to 2 mm, f/2.8 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d16, d18
    1: (1.66, 0.82, 0.55, 0.138725),
    2: (1.13, 1.7, 0.19, 0.148398),
    3: (0.57, 2.37, 0.09, 0.148505),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-0.0400112, -0.13112, -0.0796954, -0.650977),
}  # fmt: skip


def rows(d8, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (90.288, 0.18, 1.772499),  # 1
        (-7.981, 0.03, None),
        (3.762, 0.09, 1.719995),
        (0.833, 0.33, None),
        (-17.355, 0.08, 1.531717),  # 5
        (2.279, 0.03, None),
        (1.19, 0.22, 1.84666),
        (2.143, d8, None),
        (INF, 0.12, None),
        (0.704, 0.33, 1.7433),  # 10
        (4.237, 0.08, 1.761821),
        (0.631, 0.12, None),
        (2.227, 0.27, 1.772499),
        (-2.94, d14, None),
        (2.923, 0.22, 1.603112),  # 15
        (-10.087, d16, None),
        (INF, 0.37, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813091B2/embodiment-2")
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
