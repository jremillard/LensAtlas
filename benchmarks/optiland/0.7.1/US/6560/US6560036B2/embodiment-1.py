"""Zoom viewfinder, 0.4 to 1.58 times. Optiland 0.7.1.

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
    1: (0.73, 2.9, 8.9),
    2: (4.443, 1.8103, 6.2767),
    3: (6.4, 5.03, 1.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-5.6133, 8.0814e-05, 7.7162e-07, -7.4732e-08, 1.2054e-09),
    4: (-1.6293, -0.0018982, 6.2729e-05, -1.795e-06, -1.7119e-07),
    5: (0.3589, -0.00023472, -0.00010714, 1.41914e-05, -7.5033e-07),
    7: (0.0836, 2.8776e-05, -3.8782e-05, 1.5111e-06, -3.3333e-09),
    8: (-1.158, 0.00054874, -3.1641e-05, 9.9541e-07, -1.9887e-09),
    14: (-1.381, -0.00020827, 5.3546e-06, -2.6643e-07, 3.4809e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (16.5249, 3.05, 1.52542),  # 1
        (-15.2884, d2, None),
        (-13.8221, 0.8, 1.58423),
        (10.4061, d4, None),
        (-6.3215, 0.8, 1.49235),  # 5
        (49.1476, d6, None),
        (9.8371, 3.0, 1.52542),
        (-8.3996, 0.3, None),
        (INF, 19.8095, 1.52542),
        (INF, 3.0655, None),  # 10
        (INF, 0.0, None),
        (20.8562, 29.35, 1.52542),
        (INF, 1.2, None),
        (13.8789, 2.1, 1.49235),
        (-40.423, 16.5, None),  # 15
        (INF, 0.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6560036B2/embodiment-1")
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
out["fe"] = focal_length(build(table[8:15], first=9))
out["angular_magnification_1"] = None  # this program cannot calculate it
out["angular_magnification_3"] = None  # this program cannot calculate it
print(json.dumps(out))
