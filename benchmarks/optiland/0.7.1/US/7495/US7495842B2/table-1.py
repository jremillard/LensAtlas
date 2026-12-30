"""Zoom projection lens, 14 elements, 15.89 to 30.7 mm, f/2.29 to 3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.79  # no value depends on it

POSITIONS = {  # d2, d13, d25, d27
    1: (1.03, 24.03, 34.81, 0.4982609),
    2: (4.73, 8.68, 46.47, 0.4946274),
    3: (1.05, 1.06, 57.76, 0.4934531),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-121.455, 5.87331e-05, -2.41153e-07, 1.95854e-09, -9.59617e-12, 2.58817e-14),
    20: (-38.0909, 2.22343e-05, 2.41117e-08, -4.79864e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d13, d25, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (188.997, 2.5, 1.5168),  # 1
        (-408.172, d2, None),
        (85.92, 2.0, 1.76802),
        (14.833, 5.15, None),
        (-38.8, 1.8, 1.8042),  # 5
        (54.414, 6.26, 1.6727),
        (-28.537, 2.1, None),
        (-13.906, 2.94, 1.8042),
        (-29.299, 0.2, None),
        (148.699, 4.1, 1.70154),  # 10
        (-25.648, 1.0, None),
        (-21.204, 2.04, 1.5592),
        (-65.658, d13, None),
        (25.697, 5.75, 1.497),
        (-83.974, 0.21, None),  # 15
        (37.525, 3.04, 1.497),
        (135.601, 4.79, None),
        (-33.085, 1.13, 1.8042),
        (21.363, 4.99, 1.58913),
        (-95.528, 0.2, None),  # 20
        (38.116, 6.07, 1.54072),
        (-27.327, 0.2, None),
        (-133.089, 1.64, 1.8061),
        (20.534, 8.08, 1.48749),
        (-29.43, d25, None),  # 25
        (INF, 3.0, 1.48745),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7495842B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
