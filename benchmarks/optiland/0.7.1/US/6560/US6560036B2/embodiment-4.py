"""Zoom viewfinder, angular magnification 0.4 to 1.54. Optiland 0.7.1.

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
    1: (0.7908, 2.2947, 9.3593),
    2: (5.0016, 1.179, 6.2643),
    3: (6.3473, 5.0483, 1.0492),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-7.5632, -1.6283e-05, 6.5852e-07, -3.8706e-08, 1.0413e-09),
    4: (-1.2812, -0.0008756, -1.0971e-05, 2.0548e-06, -8.6194e-08),
    7: (-2.3737, 0.00012104, -2.6389e-05, 2.0345e-06, -1.2819e-08),
    8: (-0.2486, 0.00050207, -4.4132e-06, -4.8835e-07, 6.7496e-08),
    15: (-8.6172, -4.7758e-05, 3.15e-06, -1.6131e-07, 3.4949e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (17.5506, 2.5564, 1.49241),  # 1
        (-14.8659, d2, None),
        (-16.5413, 0.9, 1.58423),
        (20.8906, d4, None),
        (-7.5695, 0.8, 1.58423),  # 5
        (17.8335, d6, None),
        (8.47, 3.5, 1.49241),
        (-8.045, 1.5988, None),
        (INF, 15.8, 1.52542),
        (INF, 3.0655, None),  # 10
        (INF, 2.1, None),
        (29.8896, 27.4991, 1.52542),
        (INF, 0.6991, None),
        (19.8152, 2.3505, 1.49241),
        (-22.7187, 16.5, None),  # 15
        (INF, 0.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6560036B2/embodiment-4")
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
out["fe"] = focal_length(build(table[8:15], first=9))
out["f1"] = focal_length(build(table[0:2], first=1))
out["f2"] = focal_length(build(table[2:4], first=3))
out["f3"] = focal_length(build(table[4:6], first=5))
out["f4"] = focal_length(build(table[6:8], first=7))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
