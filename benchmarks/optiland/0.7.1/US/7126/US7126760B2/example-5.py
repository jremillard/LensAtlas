"""Zoom lens, 15 elements, 4.625 to 45.035 mm, f/1.664 to 2.838. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.23  # no value depends on it

POSITIONS = {  # d7, d14, d22, d27, d30
    1: (1.0, 35.0, 12.4, 2.0, 3.293447),
    2: (28.305, 7.695, 8.778, 5.622, 3.333395),
    3: (32.8, 3.2, 9.803, 4.597, 3.332608),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.107025, 2.40793e-05, 5.26515e-08, -8.58714e-10),
    11: (0.107025, -2.40793e-05, -5.26515e-08, 8.58714e-10),
    16: (-0.21328, -1.44295e-05, -3.80519e-09, 0.0),
    17: (-0.21328, 1.44295e-05, 3.80519e-09, 0.0),
    26: (-1.39591, -3.0445e-05, 8.31026e-08, 0.0),
    27: (-1.39591, 3.0445e-05, -8.31026e-08, 0.0),
}  # fmt: skip


def rows(d7, d14, d22, d27, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (350.0, 2.5, 1.84665),  # 1
        (50.297, 7.75, 1.49699),
        (INF, 0.2, None),
        (71.09, 4.9, 1.806),
        (700.0, 0.2, None),  # 5
        (44.207, 5.3, 1.83499),
        (132.372, d7, None),
        (132.372, 1.0, 1.83499),
        (10.133, 6.0, None),
        (-21.153, 1.35, 1.60602),  # 10
        (21.153, 1.35, None),
        (26.017, 3.6, 1.84665),
        (-26.017, 1.0, 1.83401),
        (INF, d14, None),
        (INF, 2.5, None),  # 15
        (24.174, 3.0, 1.5145),
        (-24.174, 0.8, None),
        (INF, 1.05, 1.80518),
        (60.0, 3.5, None),
        (-22.996, 1.0, 1.6968),  # 20
        (22.996, 1.8, 1.84665),
        (INF, d22, None),
        (28.183, 3.0, 1.48749),
        (-28.183, 1.0, 1.84665),
        (54.088, 1.0, None),  # 25
        (14.98, 4.5, 1.5145),
        (-14.98, d27, None),
        (INF, 20.0, 1.58913),
        (INF, 3.0, 1.51633),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7126760B2/example-5")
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
