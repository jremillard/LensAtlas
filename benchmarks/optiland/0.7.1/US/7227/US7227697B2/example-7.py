"""Zoom lens, 5 elements, 3.6 to 10.8 mm, f/2.8 to 4.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.18  # no value depends on it

POSITIONS = {  # d3, d6, d8, d12
    1: (4.4, 0.44, 0.94, 0.551637),
    2: (2.18, 0.53, 3.07, 0.474853),
    3: (0.26, 1.07, 4.46, 0.363152),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.00672926, 0.00115286, -5.2679e-05),
    3: (0.0, -0.0088981, 0.00148887, 5.88055e-05),
    5: (-1.007, 0.00159735, -0.00261339, 0.0),
    6: (0.0, 0.0308596, -0.010271, 0.0016186),
    8: (-0.405, -0.00612497, 0.024745, -0.00485178),
    10: (-1.024, -0.00106816, -0.000643565, 5.39028e-06),
}  # fmt: skip


def rows(d3, d6, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-54.769, 0.5, 1.6935),  # 1
        (3.126, 0.7, 1.84666),
        (3.947, d3, None),
        (INF, -0.06, None),
        (1.992, 1.21, 1.497),  # 5
        (-2.932, d6, None),
        (15.805, 0.5, 1.60687),
        (1.891, d8, None),
        (-4.095, 0.73, 1.84666),
        (-3.011, 2.47, None),  # 10
        (INF, 0.5, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7227697B2/example-7")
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
