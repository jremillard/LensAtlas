"""Zoom lens, 16 elements, 30.984 to 64.072 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d7, d10, d21, d23
    1: (4.121, 15.948, 29.619, 3.282, 13.191),
    2: (22.578, 8.302, 15.507, 6.117, 13.657),
    3: (34.261, 2.838, 1.742, 8.993, 18.326),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.8732e-06, -5.1904e-09, -2.0546e-11, -2.0037e-14),
    12: (0.0, 3.3028e-06, -2.7258e-09, -2.9138e-11, 0.0),
    22: (0.0, -1.8064e-06, -5.9294e-10, -1.3208e-11, 2.6206e-14),
    23: (0.0, -2.7807e-06, -6.4726e-09, -1.8245e-11, -2.7772e-14),
}  # fmt: skip


def rows(d2, d7, d10, d21, d23):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (95.747, 9.093, 1.62041),  # 1
        (-4231.234, d2, None),
        (389.905, 2.101, 1.834),
        (36.958, 9.285, None),
        (-137.547, 1.851, 1.8061),  # 5
        (38.21, 5.269, 2.001),
        (130.771, d7, None),
        (94.43, 1.851, 1.48749),
        (44.748, 4.691, 1.84666),
        (165.891, d10, None),  # 10
        (80.459, 4.627, 1.58313),
        (-528.861, 3.907, None),
        (INF, 6.373, None),
        (-53.306, 1.969, 1.72825),
        (164.124, 8.447, 1.497),  # 15
        (-55.829, 0.197, None),
        (179.277, 9.341, 1.59282),
        (-55.097, 0.197, None),
        (48.859, 2.101, 1.801),
        (25.861, 13.177, 1.59282),  # 20
        (-242.253, d21, None),
        (102.358, 1.707, 1.6935),
        (24.648, d23, None),
        (52.182, 6.491, 1.95375),
        (-70.683, 1.647, None),  # 25
        (-85.48, 1.589, 1.68893),
        (28.361, 4.253, 1.91082),
        (49.868, 23.499, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11846764B2/example-5")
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
