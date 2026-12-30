"""Zoom lens, 6 elements, 24 to 48 mm, f/4.3 to 8.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (5.6, 6.238578),
    2: (3.35, 12.751781),
    3: (0.69, 28.130536),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.000135466, -5.33741e-06, 4.15846e-08, -1.40359e-08, 0.0),
    7: (0.0, 0.000225815, 8.39612e-07, 2.01894e-08, -1.00922e-08, 0.0),
    10: (0.0, 0.000184318, -3.55273e-06, 3.60674e-07, -1.01797e-08, 1.11433e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (10.384, 1.2, 1.575006),  # 1
        (15.386, 1.24, None),
        (-14.506, 0.85, 1.84666),
        (-26.273, 0.9, None),
        (INF, 1.15, None),  # 5
        (-31.831, 1.4, 1.58306),
        (-143.217, 0.3, None),
        (19.615, 2.7, 1.518229),
        (-9.264, d9, None),
        (-29.226, 1.85, 1.58306),  # 10
        (-25.614, 4.45, None),
        (-7.301, 1.1, 1.712995),
        (-28.164, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6384986B1/example-9")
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
