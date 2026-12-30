"""Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 6.8. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8
    1: (21.313, 44.390752),
    2: (10.618, 54.573598),
    3: (3.33, 67.681468),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.5867, -2.1535e-05, 1.1377e-07, -3.2504e-09),
    4: (0.3302, -2.983e-05, -7.3532e-08, -6.624e-10),
    5: (0.2008, -2.1137e-05, 1.0029e-07, -1.5924e-09),
    7: (-0.01807, 1.2837e-05, -4.4904e-07, -2.6534e-09),
    8: (0.0358, 7.4414e-05, -1.2907e-07, -2.0313e-09),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (233.081, 1.2, 1.6779),  # 1
        (14.06, 3.8, None),
        (34.217, 3.8, 1.765),
        (234.668, d4, None),
        (14.891, 5.6, 1.5255),  # 5
        (-219.341, 6.0, None),
        (87.599, 3.0, 1.8335),
        (40.213, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5283693A/embodiment-3")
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
