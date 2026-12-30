"""Zoom lens, 11 elements, 5.899 to 23.611 mm, f/3.04 to 3.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d10, d19, d21
    1: (1.0, 14.87, 4.812, 0.998771),
    2: (5.956, 6.058, 7.771, 0.998712),
    3: (14.67, 0.882, 9.585, 0.999901),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.06563, -2.49787e-06, 1.31109e-08, -2.07098e-10, 7.80637e-13),
    6: (117.23187, 0.000194059, -3.8947e-06, 6.63457e-08, -6.24076e-10),
    18: (-2.7548, 1.24489e-05, 1.01915e-05, -8.16729e-07, 2.67482e-08),
}  # fmt: skip


def rows(d5, d10, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (34.733, 1.0, 1.84666),  # 1
        (23.249, 2.992, 1.497),
        (50.425, 0.1, None),
        (19.468, 3.048, 1.72916),
        (67.451, d5, None),  # 5
        (86.341, 0.8, 1.80518),
        (5.603, 4.512, None),
        (-9.394, 0.8, 1.497),
        (13.186, 2.087, 1.84666),
        (-33.54, d10, None),  # 10
        (INF, 0.1, None),
        (9.855, 1.418, 1.74077),
        (615.63, 1.279, None),
        (8.944, 1.382, 1.84666),
        (4.082, 2.977, 1.64),  # 15
        (-6.047, 2.648, 1.8061),
        (8.079, 1.883, None),
        (8.267, 2.364, 1.48749),
        (-13.748, d19, None),
        (INF, 1.98, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7031074B2/example-1")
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
