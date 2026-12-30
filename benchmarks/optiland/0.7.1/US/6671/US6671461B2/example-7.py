"""Zoom viewfinder with a picture inside, 7 elements, 0.743 to 2.07 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (9.1683, 4.8993, 6.6171),
    2: (7.1925, 8.2891, 5.2031),
    3: (3.4339, 16.2507, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.2949, 6.66017e-06, -2.62591e-07, 1.12121e-09),
    3: (-0.2625, -7.9719e-05, -6.29748e-07, -1.17464e-09),
    4: (-0.0226, 9.61346e-05, -6.24988e-07, -2.63996e-09),
    5: (0.2132, 0.000622361, -3.35122e-05, 7.43683e-07),
    6: (-0.0427, 3.84712e-05, -2.913e-05, 6.92795e-07),
    8: (0.1561, 0.000224263, -1.03011e-06, 3.32247e-08),
    9: (0.0135, -5.19982e-06, -1.46612e-06, 0.0),
    12: (0.0, -0.00119998, 1.07234e-05, 0.0),
    15: (0.0, 7.35154e-05, 2.26014e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (81.9602, 1.0, 1.58423),  # 1
        (10.0611, d2, None),
        (10.3753, 4.3253, 1.52542),
        (-20.8601, d4, None),
        (-10.0315, 1.0, 1.58425),  # 5
        (10.3315, d6, None),
        (11.2984, 9.9, 1.52542),
        (-23.0708, 0.5, None),
        (15.8095, 22.553, 1.52542),
        (INF, 2.257, None),  # 10
        (INF, 2.55, None),
        (15.4188, 15.56, 1.52542),
        (-37.3902, 1.75, None),
        (20.4078, 5.32, 1.43389),
        (-14.4726, 17.0491, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6671461B2/example-7")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
out["objective_1"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[2])
out["objective_2"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[3])
out["objective_3"] = focal_length(build(table[0:10], first=1))
out["angular_magnification_1"] = None  # this program cannot calculate it
out["fe"] = None  # this program cannot calculate it
out["angular_magnification_2"] = None  # this program cannot calculate it
out["angular_magnification_3"] = None  # this program cannot calculate it
print(json.dumps(out))
