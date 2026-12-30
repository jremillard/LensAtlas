"""Zoom viewfinder with a picture inside, 7 elements, 0.574 to 1.68 times. Optiland 0.7.1.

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
    1: (21.4497, 1.0, 1.9906),
    2: (10.4751, 7.7777, 3.8269),
    3: (6.4304, 16.8353, 1.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.3022, -0.000200833, 3.41784e-06, -1.63261e-08),
    3: (-0.1825, -0.000254261, 5.60513e-07, -3.79136e-09),
    6: (-0.0762, -0.000157743, -3.09431e-06, 4.76542e-08),
    8: (0.1928, 4.63808e-05, -2.97595e-07, 8.60163e-09),
    12: (0.0, -0.000608556, -8.85765e-06, 0.0),
    14: (0.0, 0.000152011, -1.19503e-06, 0.0),
    15: (0.0, 0.000106106, 8.55846e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-27.7265, 0.7033, 1.58423),  # 1
        (12.5528, d2, None),
        (11.361, 3.8444, 1.49241),
        (-15.8341, d4, None),
        (-18.1098, 0.7, 1.58423),  # 5
        (11.6071, d6, None),
        (53.8289, 12.8726, 1.52542),
        (-14.5655, 1.0, None),
        (23.4433, 34.8807, 1.52542),
        (-28.7418, 1.4329, None),  # 10
        (INF, 6.9526, None),
        (-12.6182, 3.6221, 1.58423),
        (-15.2579, 1.1803, None),
        (24.0716, 8.3376, 1.52542),
        (-11.3348, 15.7651, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6671461B2/example-4")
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
