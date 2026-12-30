"""Wide-angle zoom lens for a video camera, 7 elements, 3 to 8.67 mm, f/2.041 to 3.141. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.15  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (13.07, 1.0, 0.8125876),
    2: (2.607, 5.158, 0.81931),
    3: (1.694, 6.211, 0.8208365),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0001927, 3.203e-06, -9.79e-08, 2.362e-09),
    10: (0.0, -0.0008338, -4.188e-05, -2.641e-06, -1.39e-07),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (12.636, 1.0, 1.6779),  # 1
        (5.779, 2.24, None),
        (14.549, 0.8, 1.6968),
        (4.557, 1.98, None),
        (5.791, 2.0, 1.7552),  # 5
        (7.453, d6, None),
        (INF, 1.0, None),
        (5.508, 2.1, 1.56883),
        (-33.958, 0.1, None),
        (5.738, 2.5, 1.60311),  # 10
        (-7.244, 0.7, 1.74),
        (3.581, 0.38, None),
        (8.806, 1.4, 1.68893),
        (-24.167, d14, None),
        (INF, 4.5, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5552937A/table-17")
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
