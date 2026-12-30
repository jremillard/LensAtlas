"""Zoom viewfinder with a picture inside, 7 elements, 0.429 to 2.024 times. Optiland 0.7.1.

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
    1: (10.3532, 1.25, 8.8787),
    2: (6.2169, 7.8558, 6.4091),
    3: (1.8288, 17.653, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.3022, 1.94109e-05, -1.53742e-06, 9.18621e-09),
    3: (-0.2549, -7.62311e-05, -2.11044e-06, 9.22506e-09),
    4: (-0.0175, 0.000118065, -1.28525e-06, 1.15858e-08),
    5: (0.2594, 0.000773262, -4.07569e-05, 6.35774e-07),
    6: (-0.0434, 2.49683e-05, -3.63701e-05, 8.31505e-07),
    8: (0.1534, 0.000167581, -1.3421e-06, 5.76435e-09),
    9: (0.0177, 9.17386e-06, -1.80151e-06, 0.0),
    12: (0.0, -0.000302442, -2.91068e-06, 0.0),
    15: (0.0, 5.38216e-05, 6.59977e-08, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (244.6491, 1.0, 1.58423),  # 1
        (10.7182, d2, None),
        (9.8239, 4.5281, 1.52542),
        (-19.658, d4, None),
        (-9.4259, 1.0, 1.58425),  # 5
        (9.7259, d6, None),
        (13.6837, 9.9, 1.52542),
        (-17.509, 0.5, None),
        (15.669, 22.4657, 1.52542),
        (INF, 2.3443, None),  # 10
        (INF, 4.2463, None),
        (24.2774, 15.9476, 1.52542),
        (-225.2944, 2.0463, None),
        (37.1333, 3.6458, 1.52542),
        (-14.1787, 16.8295, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6671461B2/example-16")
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
