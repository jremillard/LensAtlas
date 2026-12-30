"""Zoom lens, 11 elements, 6.87 to 19.57 mm, f/4.04 to 5.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d11, d14, d19, d21, d25
    1: (0.45, 6.387, 4.605, 2.084, 2.76, 0.608373),
    2: (3.26, 3.577, 2.669, 2.893, 3.887, 0.681462),
    3: (5.537, 1.3, 0.5, 4.057, 4.892, 0.898241),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.000108007, -5.8797e-06, 5.77649e-07, -2.94665e-08, 3.70983e-10),
    6: (0.0, -3.56499e-05, -6.87056e-06, 9.18136e-07, -5.49404e-08, 9.83355e-10),
    13: (0.0, -0.000182051, -2.67038e-06, 4.23975e-07, -6.606e-08, 0.0),
    15: (0.0, -0.000249413, 4.70675e-07, -4.82434e-07, 6.48394e-08, 0.0),
    20: (0.0, -0.00159508, 1.78728e-05, -5.53224e-06, 1.77901e-06, 0.0),
    21: (0.0, -0.000720235, 5.98285e-05, -1.60392e-05, 1.92352e-06, 0.0),
    22: (0.0, -0.00157926, 0.000374602, -3.42983e-05, 1.77168e-06, -4.76967e-08),
    23: (0.0, -0.00423329, 0.000463625, -3.61759e-05, 1.68228e-06, -4.32667e-08),
}  # fmt: skip


def rows(d6, d11, d14, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (45.294, 0.6, 2.1435),  # 1
        (14.737, 1.38, None),
        (INF, 7.24, 1.84666),
        (INF, 0.2, None),
        (11.73, 2.12, 1.80139),  # 5
        (-40.551, d6, None),
        (-37.715, 0.5, 1.90366),
        (7.535, 1.13, None),
        (-24.873, 0.5, 1.72916),
        (9.249, 1.0, 2.1435),  # 10
        (32.789, d11, None),
        (INF, 0.2, None),
        (8.805, 0.9, 1.80892),
        (16.182, d14, None),
        (6.932, 1.29, 1.58313),  # 15
        (2909.424, 1.65, None),
        (9.206, 0.51, 1.90366),
        (3.827, 2.0, 1.497),
        (-15.871, d19, None),
        (-123.033, 1.23, 1.607),  # 20
        (9.107, d21, None),
        (13.63, 1.59, 1.53048),
        (16.844, 2.93, None),
        (INF, 0.84, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8405914B2/example-4")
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
