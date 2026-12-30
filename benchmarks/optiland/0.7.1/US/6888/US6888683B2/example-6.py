"""Zoom lens, 8 elements, 6.76 to 19.09 mm, f/2.88 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.34  # no value depends on it

POSITIONS = {  # d4, d10, d13, d17
    1: (18.47, 3.57, 2.08, 3.049742),
    2: (6.45, 3.25, 9.63, 3.052412),
    3: (2.34, 3.29, 16.82, 3.06535),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.50011, 0.000534016, -7.35171e-07, -3.40652e-09, -1.3786e-10),
    8: (-0.304524, 4.53886e-05, 1.51254e-06, -2.49007e-08, -5.02936e-09),
}  # fmt: skip


def rows(d4, d10, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (113.018, 1.5, 1.80238),  # 1
        (5.744, 1.97, None),
        (10.228, 2.7, 1.846659),
        (33.176, d4, None),
        (INF, 0.8, None),  # 5
        (15.337, 1.3, 1.696797),
        (-78.663, 0.2, None),
        (6.997, 2.86, 1.7433),
        (-13.532, 0.7, 1.749497),
        (5.016, d10, None),  # 10
        (18.343, 0.6, 1.846659),
        (9.017, 2.0, 1.563839),
        (-47.741, d13, None),
        (21.0, 1.65, 1.6727),
        (-135.884, 1.5, None),  # 15
        (INF, 3.1, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6888683B2/example-6")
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
