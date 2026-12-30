"""Zoom lens, 11 elements, 6.46 to 31.001 mm, f/3.64 to 4.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d12, d15, d20, d21, d25
    1: (1.0, 18.86, 8.44, 6.8, 10.49, 1.91),
    2: (10.93, 8.94, 4.11, 11.13, 9.6, 2.8),
    3: (18.86, 1.0, 2.07, 13.07, 11.4, 1.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.748, 5.4285e-05, 1.60485e-07, 5.72772e-10, 1.54234e-11),
    8: (-0.769, -0.000173713, 1.43381e-06, -6.28482e-08, 1.23906e-09),
    16: (-10.741, -0.000236898, -2.98324e-06, -1.16695e-07, 0.0),
    17: (0.0, -8.67559e-05, -1.50524e-06, -9.02808e-08, 8.16542e-10),
}  # fmt: skip


def rows(d6, d12, d15, d20, d21, d25):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (9484.771, 1.0, 1.84666),  # 1
        (21.472, 1.8, None),
        (INF, 10.4, 1.834),
        (INF, 0.1, None),
        (41.426, 3.18, 1.7432),  # 5
        (-18.992, d6, None),
        (-18.723, 1.0, 1.8061),
        (9.372, 1.91, None),
        (-20.685, 1.07, 1.8061),
        (635.707, 0.1, None),  # 10
        (39.589, 2.06, 1.84666),
        (-21.78, d12, None),
        (INF, 1.01, None),
        (28.468, 2.52, 1.8061),
        (118.663, d15, None),  # 15
        (28.871, 5.0, 1.48749),
        (-11.414, 0.1, None),
        (1849.026, 1.48, 1.72916),
        (-33.641, 1.1, 1.80518),
        (35.506, d20, None),  # 20
        (INF, d21, None),
        (14.028, 0.8, 1.84666),
        (6.567, 0.16, None),
        (6.982, 2.9, 1.72916),
        (93.363, d25, None),  # 25
        (INF, 0.76, 1.54771),
        (INF, 0.55, None),
        (INF, 0.5, 1.51633),
        (INF, 1.0, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7593629B2/example-2")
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
