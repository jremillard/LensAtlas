"""Zoom lens, 6 elements, 10 to 40 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d4, d8, d9, d13
    1: (3.25, 40.502, 14.441, 26.881003),
    2: (21.685, 22.068, 13.446, 27.875207),
    3: (36.268, 7.485, 14.81, 26.511859),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.0001093, 9.9836e-07, -1.1537e-08),
    7: (0.0, -1.4236e-05, 5.9404e-07, -5.6849e-09),
    13: (0.0, 0.00011895, -1.4005e-07, 3.068e-08),
}  # fmt: skip


def rows(d4, d8, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (41.4376, 2.0, 1.80518),  # 1
        (24.648, 1.9318, None),
        (26.3554, 9.3025, 1.60729),
        (-139.1914, d4, None),
        (-20.4821, 0.9998, 1.883),  # 5
        (17.3498, 5.0011, None),
        (-32.6825, 2.5008, 1.84666),
        (-15.9197, d8, None),
        (INF, d9, None),
        (34.7816, 1.0002, 1.84666),  # 10
        (16.4372, 0.5685, None),
        (11.4422, 9.6044, 1.60311),
        (-32.5904, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4925280A/embodiment-9")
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
