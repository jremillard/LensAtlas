"""Zoom lens, 3 elements, 35.7 to 68.5 mm, f/3.5 to 6.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6
    1: (28.32, 6.0),
    2: (20.84, 21.2),
    3: (15.79, 41.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, 4.2262e-05, 3.0449e-07, -2.2329e-08, 1.0317e-09, -2.2266e-11, 1.7962e-13),
    5: (0.0, 5.9631e-08, -3.8893e-08, -4.4722e-10, 4.091e-12, 1.9795e-14, -1.6238e-16),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 6: radius, thickness, index."""
    return [
        (-14.3416, 5.157, 1.85504),  # 1
        (-24.109, 0.1, None),
        (26.025, 9.74, 1.48914),
        (-18.543, d4, None),
        (-27.285, 0.7, 1.77621),  # 5
        (245.74, d6, None),  # 6
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4936661A/table-i")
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
