"""Zoom projection lens, 14 elements, 15.95 to 30.88 mm, f/2.29 to 3.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d11, d13, d24, d28
    1: (1.12, 2.77, 26.33, 34.0, 0.5021178),
    2: (6.41, 2.73, 12.25, 42.83, 0.5009818),
    3: (3.91, 2.63, 0.79, 56.89, 0.4944993),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0796038, 3.97652e-05, -1.14829e-07, 1.25128e-09, -7.25279e-12, 2.31217e-14),
    19: (8.42575, 2.56255e-05, 1.41394e-08, -2.1301e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d13, d24, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (125.374, 2.38, 1.48749),  # 1
        (-400.0, d2, None),
        (84.321, 2.0, 1.8061),
        (13.466, 6.83, None),
        (-25.35, 1.5, 1.67003),  # 5
        (41.963, 3.71, 1.7552),
        (-26.795, 1.96, None),
        (-12.935, 1.4, 1.8042),
        (-32.918, 0.2, None),
        (-168.775, 2.35, 1.48749),  # 10
        (-34.504, d11, None),
        (-228.61, 2.32, 1.54814),
        (-37.524, d13, None),
        (25.334, 5.73, 1.497),
        (-60.057, 0.2, None),  # 15
        (88.405, 2.0, 1.48749),
        (400.0, 5.94, None),
        (-28.722, 4.35, 1.8061),
        (-68.9, 5.69, None),
        (-269.761, 3.83, 1.58144),  # 20
        (-25.902, 0.2, None),
        (-400.0, 1.4, 1.801),
        (21.188, 6.98, 1.497),
        (-36.008, d24, None),
        (-100.0, 3.0, 1.7725),  # 25
        (-44.0, 0.66, None),
        (INF, 3.0, 1.48745),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7548378B2/table-10")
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
