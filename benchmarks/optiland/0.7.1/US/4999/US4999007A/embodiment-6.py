"""Zoom lens, 4 elements, 7 to 14 mm, f/2.2 to 3.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.35  # no value depends on it

POSITIONS = {  # d2, d3, d5, d8
    1: (23.773, 0.8, 0.8, 14.72243),
    2: (16.768, 0.8, 6.698, 14.72247),
    3: (12.098, 0.8, 14.562, 14.72251),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00014121, 1.0111e-06, 1.346e-08),
    5: (0.0, 3.6912e-05, 1.5117e-07, -1.7931e-08),
    8: (0.0, -8.5254e-05, 6.9883e-06, -2.472e-07),
}  # fmt: skip


def rows(d2, d3, d5, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (23.6096, 1.2, 1.49216),  # 1
        (5.75, d2, None),
        (INF, d3, None),
        (22.0057, 2.8, 1.49216),
        (-14.1089, d5, None),  # 5
        (39.1457, 4.8, 1.51633),
        (-6.35, 1.2, 1.78472),
        (-14.0783, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4999007A/embodiment-6")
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
