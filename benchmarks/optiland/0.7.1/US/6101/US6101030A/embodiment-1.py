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
    1: (8.5709, 5.17808, 1.19998),
    2: (1.94057, 6.3369, 6.67109),
    3: (1.32797, 0.83742, 12.78317),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.9715e-05, 2.813e-05, -9.5257e-07, 6.4364e-09),
    3: (0.0, 3.8604e-05, 3.4138e-06, -4.9997e-06, 1.7803e-07),
    5: (0.0, -0.00061504, -6.1442e-06, 2.7676e-06, -7.4064e-08),
    12: (0.0, -3.0164e-05, -5.0477e-06, -1.3172e-09, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-20.4985, 1.0, 1.58423),  # 1
        (8.6073, d2, None),
        (9.1569, 2.1622, 1.49241),
        (24.2323, d4, None),
        (19.7137, 3.5339, 1.49241),  # 5
        (-8.2161, d6, None),
        (INF, 13.75, 1.52542),
        (INF, 4.5798, None),
        (INF, 0.0, None),
        (11.7766, 29.5, 1.52542),  # 10
        (INF, 1.6585, None),
        (16.0424, 2.0, 1.49241),
        (-30.6819, 16.5, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6101030A/embodiment-1")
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
