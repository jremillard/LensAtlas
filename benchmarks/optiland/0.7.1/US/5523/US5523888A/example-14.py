"""Zoom lens, 10 elements, 28.8 to 101.55 mm, f/4.6 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d14, d20
    1: (14.44, 0.8, 9.84, 6.868045),
    2: (10.4, 3.99, 3.56, 27.434588),
    3: (1.03, 8.73, 0.33, 55.344828),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (4.289, -9.288e-05, -5.863e-07, -1.682e-08),
    13: (1.209, 1.54e-05, 2.439e-07, 1.04e-08),
    14: (-0.004117, 7.248e-06, 1.622e-08, 7.433e-09),
}  # fmt: skip


def rows(d4, d7, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-134.92, 1.2, 1.77249),  # 1
        (26.1, 1.12, None),
        (31.65, 2.8, 1.84665),
        (185.2, d4, None),
        (19.39, 0.9, 1.84665),  # 5
        (13.24, 3.5, 1.48749),
        (-40.18, d7, None),
        (INF, 2.58, None),
        (-25.05, 2.04, 1.80518),
        (-105.85, 0.32, None),  # 10
        (-46.68, 6.69, 1.63853),
        (-12.71, 0.5, None),
        (-19.02, 2.0, 1.49171),
        (-14.66, d14, None),
        (-32.57, 2.7, 1.80518),  # 15
        (-18.94, 1.34, None),
        (-30.58, 1.3, 1.77249),
        (-432.78, 5.47, None),
        (-13.62, 1.5, 1.77249),
        (-61.42, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5523888A/example-14")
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
