"""Projection television lens with a thin correction lens, 6 lenses, f = 130.3 mm. Optiland 0.7.1.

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

POSITIONS = {  # d8, d10
    1: (44.87, 39.69),
    2: (48.22, 30.09),
    3: (51.78, 22.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.078e-07, -8.541e-11, 4.895e-15, -4.086e-18, 8.618e-22, -6.304e-26),
    2: (0.0, -2.154e-07, -7.388e-11, 8.12e-15, -3.506e-18, 7.248e-22, -5.796e-26),
    9: (0.0, 1.118e-06, -2.04e-10, -1.373e-13, 4.412e-17, 1.932e-20, -7.326e-24),
    10: (0.0, 1.483e-06, -3.031e-10, -8.927e-15, -3.316e-17, 3.663e-20, -8.052e-24),
}  # fmt: skip


def rows(d8, d10):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (195.212, 17.3, 1.491),  # 1
        (-1341.86, 43.34, None),
        (-255.343, 5.89, 1.689),
        (123.557, 1.03, None),
        (131.041, 28.64, 1.589),  # 5
        (-177.99, 0.2, None),
        (109.648, 30.28, 1.517),
        (-205.352, d8, None),
        (-127.299, 7.961, 1.491),
        (-211.498, d10, None),  # 10
        (-58.675, 6.0, 1.526),
        (-60.201, 7.0, 1.41),
        (INF, -8.545684, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4900139A/table-2")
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
