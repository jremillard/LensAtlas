"""Zoom lens, 8 elements, 9.03 to 49.99 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.45  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19
    1: (0.2, 0.8, 44.526, 10.47463),
    2: (25.682, 12.199, 7.645, 10.45538),
    3: (40.757, 0.8, 3.969, 10.41334),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0798, -1.8381e-05, -5.4335e-07, 2.7831e-09),
    13: (3.3655, -7.74e-07, -5.013e-07, -6.9081e-10),
    17: (-1.4297, 4.8521e-05, -2.6079e-06, 7.7605e-08),
}  # fmt: skip


def rows(d4, d8, d10, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (49.3751, 1.9, 1.80518),  # 1
        (32.061, 1.3558, None),
        (33.9112, 10.0, 1.6968),
        (-1341.8259, d4, None),
        (238.1045, 1.53, 1.48749),  # 5
        (15.3165, 6.12, None),
        (-33.9198, 1.53, 1.48749),
        (47.4871, d8, None),
        (57.8704, 2.68, 1.84666),
        (165.2504, d10, None),  # 10
        (INF, 0.5344, None),
        (15.5559, 5.3688, 1.713),
        (-59.5659, 4.1627, None),
        (-14.6363, 1.5, 1.69895),
        (12.3428, 0.3931, None),  # 15
        (13.2176, 5.0166, 1.6968),
        (-12.7471, 1.0, None),
        (INF, 5.3, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906079A/embodiment-23")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
