"""Zoom viewfinder with real image, 0.35 to 0.94 times. Optiland 0.7.1.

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
    1: (8.46461, 5.2255, 1.2),
    2: (2.03837, 6.18202, 6.66972),
    3: (0.98527, 1.24109, 12.66375),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00037011, 9.0151e-06, -5.794e-07, 1.122e-08),
    3: (0.0, -0.00069, -2.7618e-05, 1.0024e-06, -3.7851e-08),
    5: (0.0, -0.00060036, 6.5626e-06, -1.4607e-07, 9.3357e-09),
    12: (0.0, -0.00013413, 3.6868e-06, -1.836e-07, 2.8487e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-13.6607, 1.0, 1.58423),  # 1
        (11.0203, d2, None),
        (5.8847, 2.3249, 1.49241),
        (10.4609, d4, None),
        (13.325, 3.5147, 1.49241),  # 5
        (-9.7252, d6, None),
        (INF, 13.75, 1.52542),
        (INF, 3.1316, None),
        (INF, 0.0, None),
        (9.744, 29.5, 1.52542),  # 10
        (INF, 1.7386, None),
        (12.1218, 2.1, 1.49241),
        (-85.0138, 16.5, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6101030A/embodiment-6")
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
