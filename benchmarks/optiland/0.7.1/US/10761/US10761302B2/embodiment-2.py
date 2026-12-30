"""Zoom lens, 18 elements, 35.04 to 350.37 mm, f/3.5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d16, d24, d27, d32
    1: (3.4, 90.17, 32.03, 5.26, 24.02, 40.134405),
    2: (67.03, 26.54, 11.41, 12.62, 37.28, 40.123387),
    3: (94.3, -0.73, 5.78, 13.0, 42.53, 40.158166),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (-0.858884, 2.44009e-06, 1.3647e-09, 1.12686e-12, 0.0, 0.0),
    17: (-0.101514, -6.32569e-07, 5.54329e-10, -1.93658e-13, 9.12265e-16, 7.72177e-19),
    18: (-94.0298, 3.26479e-06, 2.1808e-10, -3.31254e-12, 9.74931e-15, -9.91021e-18),
}  # fmt: skip


def rows(d7, d15, d16, d24, d27, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (231.052, 4.82, 1.9165),  # 1
        (107.148, 11.4, 1.497),
        (3964.23, 0.44, None),
        (106.358, 8.16, 1.59522),
        (332.956, 0.44, None),  # 5
        (172.269, 4.74, 1.76385),
        (351.01, d7, None),
        (743.763, 2.92, 1.85135),
        (30.819, 15.14, None),
        (-68.206, 2.04, 1.76385),  # 10
        (174.625, 0.44, None),
        (86.955, 9.28, 1.85478),
        (-90.104, 3.34, None),
        (-57.558, 2.04, 1.59522),
        (-118.238, d15, None),  # 15
        (INF, d16, None),
        (30.268, 9.04, 1.85135),
        (257.283, 1.41, None),
        (68.898, 2.58, 2.001),
        (20.436, 10.01, 1.43875),  # 20
        (-103.013, 2.82, None),
        (109.505, 4.22, 1.59522),
        (-82.918, 1.75, 2.001),
        (-117.731, d24, None),
        (-308.251, 4.79, 1.95906),  # 25
        (-36.208, 1.75, 1.85135),
        (29.84, d27, None),
        (-85.853, 10.47, 1.48749),
        (-30.172, 2.19, 2.00069),
        (-52.685, 0.32, None),  # 30
        (561.918, 9.64, 1.48749),
        (-45.048, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10761302B2/embodiment-2")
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
