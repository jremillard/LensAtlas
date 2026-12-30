"""Projection zoom lens, 13 elements, 12.3 to 17.9 mm, f/2.56 to 3.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.62  # no value depends on it

POSITIONS = {  # d4, d11, d16, d23, d25
    1: (17.05, 16.68, 1.62, 0.8, 32.06),
    2: (19.19, 8.87, 2.01, 1.92, 36.224),
    3: (18.8, 3.25, 2.49, 2.52, 41.063),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-3.5116, 6.8777e-05, -1.6632e-07, 2.2067e-10, 1.2503e-14, -3.9344e-16, 4.4764e-19, -1.5954e-22),
    4: (3.008, 6.8689e-05, -8.7154e-08, -2.828e-10, 9.8307e-13, 1.0928e-15, -6.386e-18, 5.9615e-21),
    24: (-294.82, -1.1135e-05, -4.1567e-08, 4.801e-10, 8.4403e-12, 0.0, 0.0, 0.0),
    25: (24.095, 5.974e-06, 1.7198e-09, -2.0308e-10, 1.0217e-11, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d16, d23, d25):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (80.916, 3.0, 1.60311),  # 1
        (39.522, 19.99, None),
        (-122.354, 4.0, 1.53159),
        (55.77, d4, None),
        (68.2, 1.6, 2.0027),  # 5
        (26.523, 6.0, 1.75211),
        (50.03, 13.91, None),
        (-24.932, 2.28, 1.7432),
        (41.03, 1.12, None),
        (78.25, 4.91, 1.84666),  # 10
        (-43.194, d11, None),
        (30.562, 4.16, 1.7495),
        (177.867, 8.94, None),
        (18.413, 5.02, 1.51823),
        (-97.127, 0.3, None),  # 15
        (INF, d16, None),
        (-74.71, 1.6, 1.8061),
        (11.343, 5.31, 1.497),
        (-51.571, 1.84, None),
        (-21.298, 1.6, 1.83481),  # 20
        (-69.662, 0.3, None),
        (45.119, 4.57, 1.497),
        (-23.833, d23, None),
        (179.539, 2.35, 1.48749),
        (-151.43, d25, None),  # 25
        (INF, 1.0, 1.5168),
        (INF, 0.0, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10451857B2/example-13")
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
