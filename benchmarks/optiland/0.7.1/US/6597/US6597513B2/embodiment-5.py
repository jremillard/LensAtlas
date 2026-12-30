"""Zoom lens, 6 elements, 7.5 to 18 mm, f/2.7 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.37  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (14.52, 3.58, 4.21, 0.003518),
    2: (5.39, 11.04, 3.49, -0.001772),
    3: (2.5, 16.09, 3.0, -0.003674),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00015034, -9.9495e-08, 0.0),
    6: (0.0, -0.00032552, 0.0, -1.3943e-07),
    7: (0.0, 0.00021404, 0.0, 0.0),
    11: (0.0, 2.6028e-05, 0.0, 0.0),
    12: (0.0, 4.0799e-05, -8.9583e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (432.332, 1.2, 1.8061),  # 1
        (7.149, 2.41, None),
        (11.659, 1.96, 1.84666),
        (33.548, d4, None),
        (INF, 1.0, None),  # 5
        (7.332, 2.34, 1.6935),
        (-20.821, 0.1, None),
        (13.764, 2.0, 1.841),
        (46.416, 1.0, 1.84666),
        (4.758, d10, None),  # 10
        (15.03, 2.98, 1.58913),
        (-55.816, d12, None),
        (INF, 2.7, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6597513B2/embodiment-5")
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
