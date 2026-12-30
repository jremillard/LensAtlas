"""Zoom viewfinder with real image, 0.36 to 0.98 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (8.27539, 5.44463, 1.19999),
    2: (2.4455, 5.77575, 6.69877),
    3: (0.91166, 0.92008, 13.08826),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00090703, -4.1935e-06, 1.8828e-06, -3.7521e-08),
    3: (0.0, -0.00067595, 7.1527e-06, 1.5114e-07, -9.4091e-09),
    5: (0.0, -0.00084632, 3.1577e-05, -1.95e-06, -1.5774e-08),
    6: (0.0, -0.00027925, 1.2809e-05, -1.2386e-06, 0.0),
    12: (0.0, -0.00018598, 3.6333e-06, -1.5762e-07, 2.6191e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-11.9588, 1.0, 1.58423),  # 1
        (11.2246, d2, None),
        (8.921, 2.7853, 1.49241),
        (64.3493, d4, None),
        (17.2303, 3.504, 1.49241),  # 5
        (-9.8299, d6, None),
        (INF, 13.75, 1.52542),
        (INF, 3.4668, None),
        (INF, 1.0, None),
        (10.7359, 29.5, 1.52542),  # 10
        (INF, 1.0862, None),
        (10.602, 2.1, 1.49241),
        (1271.8124, 16.5, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6101030A/embodiment-4")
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
out["f_2"] = focal_length(build(table[2:4], first=3))
out["f_3"] = focal_length(build(table[4:6], first=5))
out["f_123W"] = focal_length(build(table[0:6], first=1))
out["angular_magnification_1"] = None  # this program cannot calculate it
out["angular_magnification_2"] = None  # this program cannot calculate it
out["angular_magnification_3"] = None  # this program cannot calculate it
print(json.dumps(out))
