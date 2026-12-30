"""Zoom projection lens, 10 elements, 28 to 33.6 mm, f/2 to 2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d7, d15, d19
    1: (14.83, 8.02, 3.69, 0.8, 6.184252),
    2: (12.12, 4.86, 7.05, 3.3, 6.129035),
    3: (10.23, 1.81, 9.88, 5.42, 6.037048),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.32099e-05, -5.23408e-08, 1.18988e-10, -9.11028e-13),
}  # fmt: skip


def rows(d2, d4, d7, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (194.5, 1.5, 1.48749),  # 1
        (17.32, d2, None),
        (27.27, 4.05, 1.71736),
        (652.44, d4, None),
        (46.75, 4.2, 1.72342),  # 5
        (-34.68, 1.3, 1.74077),
        (200.04, d7, None),
        (22.72, 3.0, 1.497),
        (172.92, 1.3, 1.74077),
        (21.3, 4.2, None),  # 10
        (-14.19, 1.2, 1.84666),
        (52.11, 7.2, 1.497),
        (-18.36, 0.2, None),
        (-373.88, 4.45, 1.835),
        (-34.22, d15, None),  # 15
        (66.55, 4.85, 1.80518),
        (-101.05, 5.0, None),
        (INF, 30.0, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6587279B2/embodiment-1")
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
