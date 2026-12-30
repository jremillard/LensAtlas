"""Zoom lens, 7 elements, 3.33 to 8.73 mm, f/2.8 to 4.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d10, d12, d18
    1: (5.92, 0.99, 1.17, 0.5079003),
    2: (0.8, 4.17, 3.12, 0.4387991),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0055039, -0.00025158, 1.3452e-05),
    4: (0.0, 0.0012656, -9.5692e-05, 7.6969e-06),
    6: (0.0, -0.00073518, -0.00015748, -1.2254e-05),
    10: (0.0, 0.010627, 0.0011853, 0.0004623),
    12: (0.0, 0.00033734, -0.00066874, 4.2789e-05),
    14: (0.0, 0.0033138, -4.3222e-05, 9.5167e-07),
}  # fmt: skip


def rows(d4, d10, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-4.63, 0.5, 1.6031),  # 1
        (4.48, 0.97, None),
        (7.51, 0.8, 1.7552),
        (66.64, d4, None),
        (INF, 0.0, None),  # 5
        (3.35, 1.11, 1.5831),
        (-11.9, 0.18, None),
        (5.02, 1.07, 1.6031),
        (-7.11, 0.5, 1.7552),
        (4.21, d10, None),  # 10
        (-5.11, 0.5, 1.5163),
        (13.24, d12, None),
        (6.47, 1.44, 1.6204),
        (-6.24, 0.1, None),
        (INF, 1.44, 1.5477),  # 15
        (INF, 0.8, None),
        (INF, 0.6, 1.5163),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7042651B2/embodiment-3")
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
print(json.dumps(out))
