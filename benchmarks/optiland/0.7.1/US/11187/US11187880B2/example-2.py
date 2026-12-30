"""Zoom lens, 17 elements, 13.523 to 31.838 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.68  # no value depends on it

POSITIONS = {  # d2, d9, d12, d23, d26
    1: (0.788, 29.159, 17.106, 3.282, 4.117),
    2: (14.607, 11.896, 7.955, 11.076, 5.563),
    3: (33.051, 2.317, 1.987, 19.675, 10.515),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 6.4219e-06, -3.5838e-08, 1.0623e-10, -1.9974e-13, 1.5034e-16),
    6: (0.0, 8.2647e-08, -4.9705e-08, 1.5339e-10, -3.6618e-13, 3.472e-16),
    13: (0.0, -2.5035e-06, -2.4245e-09, 2.0117e-12, -4.2546e-15, 0.0),
    14: (0.0, 3.8466e-06, -6.5759e-10, 2.0793e-12, 0.0, 0.0),
    29: (0.0, -4.2929e-05, 6.4523e-08, 1.4232e-10, -8.5105e-13, 0.0),
    30: (0.0, -3.318e-05, 8.5486e-08, 5.0997e-11, -5.6758e-13, 0.0),
}  # fmt: skip


def rows(d2, d9, d12, d23, d26):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (97.798, 7.446, 1.62299),  # 1
        (239.554, d2, None),
        (111.538, 3.02, 1.834),
        (24.388, 12.132, None),
        (350.236, 2.626, 1.58313),  # 5
        (32.444, 8.393, None),
        (-57.405, 1.983, 1.497),
        (54.472, 5.992, 2.001),
        (INF, d9, None),
        (126.889, 1.72, 1.48749),  # 10
        (41.72, 4.614, 1.801),
        (131.111, d12, None),
        (93.219, 4.497, 1.58313),
        (-182.072, 3.738, None),
        (INF, 5.289, None),  # 15
        (-81.847, 1.969, 1.72047),
        (73.954, 10.137, 1.48749),
        (-56.054, 0.197, None),
        (73.077, 11.771, 1.497),
        (-52.33, 0.197, None),  # 20
        (60.046, 2.102, 1.801),
        (23.481, 13.469, 1.59282),
        (-282.247, d23, None),
        (319.332, 1.221, 1.762),
        (17.124, 3.913, 1.80518),  # 25
        (27.02, d26, None),
        (29.938, 11.743, 1.497),
        (-29.938, 0.76, None),
        (-96.289, 1.838, 1.8061),
        (-1312.991, 19.85, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11187880B2/example-2")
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
