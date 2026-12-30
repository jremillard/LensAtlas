"""Zoom viewfinder, 0.4 to 1.54 times. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d6
    1: (0.8702, 2.7399, 8.2358),
    2: (5.1539, 1.2401, 5.5131),
    3: (6.4212, 4.6342, 0.7905),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-7.6388, -4.6149e-05, 3.9432e-06, -1.5735e-07, 2.5394e-09),
    4: (-1.1448, -0.0011263, -5.4008e-06, 3.9973e-06, -2.2895e-07),
    7: (-2.8699, -0.0001274, 1.8309e-05, 8.1522e-07, -2.1535e-08),
    8: (0.5654, 0.00033078, -1.2588e-05, 1.6935e-06, -1.0756e-08),
    15: (-7.6631, -1.7836e-05, 1.8823e-06, -6.1586e-08, 1.088e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (16.9921, 2.9342, 1.49241),  # 1
        (-15.3233, d2, None),
        (-14.3065, 0.9, 1.58423),
        (25.5407, d4, None),
        (-7.6471, 0.9, 1.58423),  # 5
        (14.123, d6, None),
        (8.4441, 3.7224, 1.49241),
        (-8.9107, 1.4972, None),
        (37.0838, 15.8, 1.52542),
        (INF, 3.072, None),  # 10
        (INF, 1.0, None),
        (26.6283, 28.0, 1.52542),
        (INF, 1.2471, None),
        (17.6624, 2.3692, 1.49241),
        (-25.3119, 16.5, None),  # 15
        (INF, 0.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6560036B2/embodiment-8")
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
out["f1"] = focal_length(build(table[0:2], first=1))
out["f2"] = focal_length(build(table[2:4], first=3))
out["f3"] = focal_length(build(table[4:6], first=5))
out["f4"] = focal_length(build(table[6:8], first=7))
out["fe"] = focal_length(build(table[11:15], first=12))
out["angular_magnification_1"] = None  # this program cannot calculate it
out["angular_magnification_3"] = None  # this program cannot calculate it
print(json.dumps(out))
