"""Zoom viewfinder with real image, 0.34 to 0.93 times. Optiland 0.7.1.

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
    1: (7.87633, 5.13769, 1.20329),
    2: (1.98656, 5.61205, 6.61869),
    3: (1.01435, 0.82369, 12.37927),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00039468, -1.8028e-05, 1.2971e-06, -3.121e-08),
    3: (0.0, -0.0010998, 3.921e-05, -6.8945e-06, 2.3443e-07),
    5: (0.0, -0.00043783, -1.3257e-05, -1.0073e-07, 7.4074e-08),
    12: (0.0, -0.00013099, 6.2753e-06, -3.1057e-07, 5.0633e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-35.193, 1.0, 1.58423),  # 1
        (6.9578, d2, None),
        (5.0366, 3.0, 1.49241),
        (8.5299, d4, None),
        (11.8781, 3.5075, 1.49241),  # 5
        (-9.7941, d6, None),
        (INF, 13.75, 1.52542),
        (INF, 1.9015, None),
        (INF, 0.0, None),
        (11.4939, 29.5, 1.52542),  # 10
        (INF, 1.8484, None),
        (13.1442, 2.1, 1.49241),
        (-54.1081, 16.5, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6101030A/embodiment-2")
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
out["f_e"] = focal_length(build(table[9:13], first=10))
out["f_2"] = focal_length(build(table[2:4], first=3))
out["f_3"] = focal_length(build(table[4:6], first=5))
out["f_123W"] = focal_length(build(table[0:6], first=1))
out["angular_magnification_1"] = None  # this program cannot calculate it
out["angular_magnification_2"] = None  # this program cannot calculate it
out["angular_magnification_3"] = None  # this program cannot calculate it
print(json.dumps(out))
