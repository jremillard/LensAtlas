"""Zoom lens, 5 elements, 39.197 to 77.831 mm, f/4.66 to 9.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (10.63, 9.733808),
    2: (4.57, 28.057085),
    3: (1.37, 47.278785),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (11.197, 6.0027e-05, -3.05236e-07, 2.07453e-08, -1.43124e-10),
    7: (48.884, 6.98327e-05, 9.28357e-08, 1.12336e-08, -1.16429e-10),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (32.475, 1.15, 1.49241),  # 1
        (34.278, 1.09, None),
        (110.765, 1.17, 1.58144),
        (9.728, 14.24, 1.51823),
        (-13.919, 0.66, None),  # 5
        (INF, d6, None),
        (-92.368, 2.01, 1.52542),
        (-72.934, 6.85, None),
        (-9.779, 1.95, 1.52542),
        (-38.676, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195210B1/embodiment-6")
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
