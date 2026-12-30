"""Zoom lens, 9 elements, 4.7988 to 23.984 mm, f/2.7257 to 5.9893. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.24  # no value depends on it

POSITIONS = {  # d3, d8, d14, d16
    1: (0.4, 7.72257, 2.19978, 3.16762),
    2: (5.03451, 3.34284, 8.52062, 1.20283),
    3: (8.33503, 0.7, 14.57717, 1.4846),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00013579, -3.3957e-06, 4.7189e-08, 0.0),
    2: (0.0, 0.00012704, -1.7806e-06, -4.5828e-10, 0.0),
    3: (0.0, 0.00017059, -5.5615e-06, 1.0432e-07, 0.0),
    6: (38.4082, -0.0015821, -4.9587e-05, 8.2596e-06, -1.9467e-08),
    7: (0.0, -0.0012464, -3.9906e-05, 3.4685e-06, 0.0),
    8: (0.0, -0.0023783, -4.5751e-05, 1.2255e-05, -3.3359e-07),
    10: (-0.1223, -0.0022778, -6.4175e-05, 3.0664e-06, -2.2602e-06),
    11: (-6.066, 6.6462e-06, 1.9775e-05, -1.8356e-05, 0.0),
    16: (0.0, 0.001359, -8.5617e-05, 1.8495e-06, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (19.326, 0.1, 1.71003),  # 1
        (15.3389, 2.3, 1.53071),
        (-77.2144, d3, None),
        (-72.4395, 0.7, 1.883),
        (5.5442, 2.0, None),  # 5
        (-25.0712, 0.5, 1.71003),
        (-8.9406, 0.8, 1.53071),
        (-52.27, d8, None),
        (INF, -0.3, None),
        (3.9529, 1.8, 1.58313),  # 10
        (-9.9056, 0.1, None),
        (4.6792, 1.0, 1.6968),
        (6.9776, 0.3, 1.8081),
        (2.5747, d14, None),
        (-20.6417, 1.5, 1.53071),  # 15
        (-8.069, d16, None),
        (INF, 0.3, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5494, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8472124B2/example-2")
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
