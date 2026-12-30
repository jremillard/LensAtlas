"""Zoom lens, 11 elements, 4.3 to 41.98 mm, f/1.85 to 2.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d10, d17, d20, d22
    1: (0.6, 10.72, 4.92, 3.08, 1.786235),
    2: (5.67, 5.66, 2.46, 5.53, 1.78344),
    3: (10.73, 0.59, 5.49, 2.5, 1.8044),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.94136, 1.7496e-05, 5.5948e-07, 2.1673e-08, 3.2009e-11),
    18: (-0.86724, -0.00013998, -9.0799e-07, 7.5672e-08, 9.7898e-11),
}  # fmt: skip


def rows(d5, d10, d17, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (31.535, 1.0, 1.84666),  # 1
        (15.053, 4.68, 1.6779),
        (-80.859, 0.17, None),
        (11.782, 2.3, 1.58913),
        (25.562, d5, None),  # 5
        (24.187, 0.5, 1.883),
        (4.223, 2.0, None),
        (-5.177, 0.5, 1.6968),
        (6.099, 1.75, 1.84666),
        (-33.278, d10, None),  # 10
        (7.877, 1.78, 1.8061),
        (53.544, 1.0, None),
        (INF, 1.0, None),
        (14.992, 0.6, 1.84666),
        (4.999, 0.02, None),  # 15
        (5.035, 2.41, 1.48749),
        (-97.681, d17, None),
        (9.539, 2.22, 1.58313),
        (-13.174, 0.5, 1.84666),
        (-19.776, d20, None),  # 20
        (INF, 3.6, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7133214B2/example-2")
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
