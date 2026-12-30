"""Zoom lens, 16 elements, 33.613 to 64.071 mm, f/2. Optiland 0.7.1.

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

POSITIONS = {  # d2, d7, d10, d21, d24
    1: (1.926, 16.47, 30.782, 3.544, 16.886),
    2: (21.352, 9.584, 16.672, 5.306, 16.694),
    3: (36.146, 4.224, 2.199, 6.393, 20.648),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -3.5961e-06, 2.9811e-09, -1.436e-12, -8.3685e-16),
    12: (0.0, 2.2997e-06, 4.6753e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d7, d10, d21, d24):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (101.807, 9.145, 1.58913),  # 1
        (-1261.681, d2, None),
        (955.511, 2.101, 1.8061),
        (35.732, 9.244, None),
        (-286.128, 1.851, 1.68893),  # 5
        (34.704, 5.507, 2.001),
        (99.749, d7, None),
        (317.133, 1.72, 1.48749),
        (47.002, 5.021, 1.84666),
        (455.88, d10, None),  # 10
        (244.645, 4.611, 1.58313),
        (-83.754, 3.151, None),
        (INF, 6.952, None),
        (-44.906, 1.969, 1.64769),
        (124.483, 8.78, 1.497),  # 15
        (-49.727, 0.197, None),
        (256.443, 8.112, 1.59282),
        (-52.284, 0.197, None),
        (88.222, 1.969, 1.71736),
        (30.942, 11.872, 1.59282),  # 20
        (-107.803, d21, None),
        (519.548, 2.733, 1.84666),
        (-131.294, 1.195, 1.58144),
        (25.935, d24, None),
        (44.571, 6.956, 1.8061),  # 25
        (-51.731, 2.065, None),
        (-48.333, 1.444, 1.65844),
        (71.489, 22.9, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11846764B2/example-3")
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
