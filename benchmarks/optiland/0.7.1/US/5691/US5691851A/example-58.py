"""Zoom lens, 6 elements, 28.17 to 90.19 mm, f/3.64 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6, d9, d11, d13
    1: (6.71, 3.06, 2.6, 1.33, 15.92, 6.391096),
    2: (4.51, 14.08, 6.37, 4.63, 3.66, 38.808095),
    3: (1.51, 0.81, 7.65, 10.58, 2.15, 62.045486),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.05789, 6.189e-06, 8.33e-09, 6.659e-11),
    5: (0.219, 1.507e-06, 3.397e-07, -8.543e-09),
    8: (13.23, 2.082e-05, -8.274e-07, 8.719e-08),
    11: (-2.612, -4.988e-05, -1.792e-08, -1.183e-10),
    12: (-0.2825, 3.173e-05, -1.666e-07, 3.858e-10),
}  # fmt: skip


def rows(d2, d4, d6, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (690.43, 1.3, 1.49699),  # 1
        (26.19, d2, None),
        (20.65, 2.3, 1.77249),
        (23.31, d4, None),
        (14.34, 2.5, 1.618),  # 5
        (68.41, d6, None),
        (INF, 0.99, None),
        (-25.73, 2.8, 1.84665),
        (-161.4, d9, None),
        (1328.46, 4.5, 1.77249),  # 10
        (-16.85, d11, None),
        (-14.43, 1.8, 1.6097),
        (-102.98, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-58")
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
