"""Zoom lens, 11 elements, 4.143 to 55.974 mm, f/1.47 to 1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d19
    1: (0.6, 24.2073, 10.768, 2.0097, 5.286145),
    2: (18.163, 6.6443, 6.9534, 5.8243, 5.280833),
    3: (22.0, 2.8073, 9.1475, 3.6302, 5.275419),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.244209, 6.83396e-05, 2.20257e-06, -3.21839e-07, 7.74963e-09),
    11: (-0.0294965, -7.49639e-05, 1.79927e-07, 2.17868e-08, -8.97526e-10),
    12: (-70.6772, -6.98136e-05, 1.77128e-06, -6.77553e-09, -6.97157e-10),
    15: (5.00685, 8.69136e-05, 3.994e-07, 2.5831e-08, -7.19329e-10),
}  # fmt: skip


def rows(d5, d10, d12, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (60.071, 1.32, 1.84666),  # 1
        (28.556, 8.03, 1.60311),
        (-156.2, 0.22, None),
        (23.639, 4.35, 1.6779),
        (64.172, d5, None),  # 5
        (64.172, 0.77, 1.7725),
        (6.6, 3.73, None),
        (-9.506, 0.88, 1.66547),
        (8.8, 2.86, 1.80518),
        (-94.27, d10, None),  # 10
        (13.417, 2.97, 1.5145),
        (-45.005, d12, None),
        (226.316, 0.79, 1.84666),
        (10.181, 2.77, 1.60602),
        (-43.189, 0.15, None),  # 15
        (12.201, 2.57, 1.56883),
        (-29.382, d17, None),
        (INF, 4.0, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5940221A/example-12")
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
