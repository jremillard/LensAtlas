"""Zoom lens for a digital camera, 5.1-14.76 mm, embodiment 2, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (15.197, 4.914, 2.701, 1.000048),
    2: (6.244, 11.173, 1.926, 1.000048),
    3: (2.263, 16.599, 2.148, 1.000048),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000249183, -4.66999e-06, 9.97049e-08, -1.47116e-09),
    2: (-0.763131, 0.000180018, -2.05581e-06, 1.30438e-07, -8.43422e-09),
    6: (-1.654745, 0.000870252, -0.000176186, 1.14168e-05, -2.43845e-06),
    7: (-7.452787, -0.000146634, -0.000211278, 4.98829e-06, -1.11244e-06),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-47.086, 1.2, 1.8061),  # 1
        (5.076, 1.45, None),
        (9.205, 2.0, 1.8052),
        (150.926, d4, None),
        (INF, 0.6, None),  # 5
        (4.456, 2.11, 1.6935),
        (-14.915, 0.08, None),
        (8.031, 0.74, 1.8467),
        (3.104, d9, None),
        (18.464, 1.57, 1.5168),  # 10
        (-18.464, d11, None),
        (INF, 2.0, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853498B2/embodiment-2-example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
