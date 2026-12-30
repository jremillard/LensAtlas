"""Zoom lens, 12 elements, 6.49 to 43.15 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d16, d20, d22, d28
    1: (0.7, 15.125, 7.565, 4.389, 4.119, 0.619437),
    2: (6.979, 8.847, 2.005, 5.2, 8.868, 0.573704),
    3: (12.925, 2.9, 0.7, 2.0, 13.373, 0.572585),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, -8.8187e-05, 8.2927e-08, 2.3552e-08, -9.9797e-10, 0.0),
    20: (0.0, 0.00044347, -3.5531e-06, 6.2481e-07, -1.8157e-08, 0.0),
    21: (0.0, 0.00033858, -2.9803e-05, 1.8591e-06, -3.81e-08, 0.0),
    22: (0.0, 0.00061105, -4.8552e-05, 3.9142e-06, -9.5812e-08, 0.0),
    23: (0.0, -0.00037916, 8.4644e-05, -5.7995e-06, 2.1518e-07, -5.3338e-09),
    24: (0.0, -0.00071053, 0.00010583, -5.1279e-06, 9.4446e-08, -1.9095e-09),
}  # fmt: skip


def rows(d8, d13, d16, d20, d22, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (130.695, 0.6, 1.84666),  # 1
        (17.724, 1.98, None),
        (INF, 11.92, 1.90366),
        (INF, 0.2, None),
        (91.833, 1.87, 1.497),  # 5
        (-21.652, 0.2, None),
        (17.995, 1.92, 1.72916),
        (-559.659, d8, None),
        (-59.282, 0.55, 1.883),
        (9.674, 1.08, None),  # 10
        (-13.806, 0.5, 1.72916),
        (9.701, 1.28, 1.92286),
        (369.171, d13, None),
        (INF, 0.6, None),
        (12.641, 1.48, 1.58313),  # 15
        (48.845, d16, None),
        (9.445, 1.3, 1.48749),
        (16.303, 4.49, 1.84666),
        (6.6, 4.12, 1.58313),
        (-27.769, d20, None),  # 20
        (90.844, 2.5, 1.607),
        (10.739, d22, None),
        (49.869, 1.87, 1.53175),
        (-16.489, 0.7, None),
        (INF, 0.5, 1.5488),  # 25
        (INF, 1.8, None),
        (INF, 0.5, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7365911B2/embodiment-3")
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
