"""Zoom lens with a folding prism, 4.1 to 11.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d9, d10, d17, d19
    1: (1.0, 7.75, 7.26, 1.11, 1.67),
    2: (4.31, 4.44, 4.27, 4.77, 1.0),
    3: (7.75, 1.0, 1.0, 7.67, 1.37),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00031608, -6.1735e-07, -4.5767e-09),
    4: (0.0, -0.00020079, -9.311e-08, 1.0294e-08),
    6: (0.0, 0.00057738, 6.1928e-06, 3.8289e-07),
    7: (0.0, -0.00012116, 2.4022e-07, 1.1537e-06),
    11: (0.0, -0.00059238, -4.7973e-06, -2.0809e-07),
    15: (0.0, -0.00015057, 2.595e-06, 4.1292e-07),
}  # fmt: skip


def rows(d5, d9, d10, d17, d19):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (-10.02, 4.25, 1.8467),  # 1
        (INF, 4.1, 1.8467),
        (INF, 0.1, None),
        (23.56, 1.96, 1.7495),
        (-13.68, d5, None),  # 5
        (-7.8, 0.7, 1.744),
        (9.64, 1.1, None),
        (20.91, 1.13, 1.7552),
        (-18.83, d9, None),
        (INF, d10, None),  # 10
        (7.84, 1.73, 1.4875),
        (-63.54, 1.08, None),
        (18.33, 1.8, 1.4875),
        (-12.12, 0.1, None),
        (15.54, 1.93, 1.6204),  # 15
        (-11.42, 2.71, 1.6989),
        (4.02, d17, None),
        (7.22, 1.62, 1.4875),
        (-20.57, d19, None),
        (INF, 0.0, 1.6779),  # 20
        (INF, 0.1, 1.5163),
        (INF, 0.6, None),
        (INF, 0.5, 1.5163),
        (INF, 1.04, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7123425B2/embodiment-2")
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
