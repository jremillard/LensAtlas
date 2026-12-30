"""Zoom lens, 17 elements, 13.523 to 31.84 mm, f/2.2. Optiland 0.7.1.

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
    1: (0.788, 24.836, 21.211, 3.321, 4.001),
    2: (16.549, 10.385, 9.696, 11.112, 4.831),
    3: (31.932, 1.313, 2.843, 20.463, 9.549),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 1.1671e-05, -6.0195e-08, 1.7505e-10, -3.0259e-13, 1.849e-16),
    6: (0.0, 4.1973e-06, -8.1751e-08, 2.3628e-10, -5.1144e-13, 3.9485e-16),
    13: (0.0, -5.029e-06, -7.327e-09, 1.6227e-11, -8.3007e-15, 0.0),
    14: (0.0, 2.905e-06, -3.6769e-09, 1.6458e-11, 0.0, 0.0),
    29: (0.0, -1.493e-05, 1.6288e-08, 2.2616e-11, -2.982e-13, 0.0),
    30: (0.0, -4.2085e-06, 2.2644e-08, 3.2079e-11, -2.5433e-13, 0.0),
}  # fmt: skip


def rows(d2, d9, d12, d23, d26):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (97.661, 7.474, 1.65844),  # 1
        (216.264, d2, None),
        (103.052, 3.02, 1.91082),
        (23.682, 10.138, None),
        (81.876, 2.626, 1.58313),  # 5
        (29.732, 10.395, None),
        (-45.52, 1.983, 1.497),
        (60.836, 6.396, 2.001),
        (-533.026, d9, None),
        (76.916, 1.851, 1.48749),  # 10
        (52.134, 3.92, 1.84666),
        (99.241, d12, None),
        (142.657, 3.6, 1.58313),
        (-199.337, 3.939, None),
        (INF, 3.29, None),  # 15
        (-270.726, 2.101, 1.762),
        (38.165, 13.73, 1.59282),
        (-61.732, 0.263, None),
        (80.155, 13.545, 1.497),
        (-42.906, 0.263, None),  # 20
        (64.916, 2.101, 1.8061),
        (22.495, 11.998, 1.59282),
        (224.702, d23, None),
        (227.061, 1.26, 1.762),
        (17.38, 3.792, 1.84666),  # 25
        (26.633, d26, None),
        (27.802, 10.871, 1.497),
        (-34.411, 0.669, None),
        (-103.935, 1.838, 1.8086),
        (INF, 19.851, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11187880B2/example-5")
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
