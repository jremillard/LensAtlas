"""Zoom projection lens, 14 elements, 15.97 to 30.93 mm, f/2.29 to 3.36. Optiland 0.7.1.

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

POSITIONS = {  # d2, d9, d12, d23, d27
    1: (1.1, 2.51, 27.47, 34.0, 0.5016644),
    2: (6.49, 2.6, 12.76, 43.23, 0.4852045),
    3: (4.0, 2.66, 0.79, 57.63, 0.4753218),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0118407, 3.70732e-05, -1.12388e-07, 1.61873e-09, -1.04618e-11, 3.42039e-14),
    18: (3.27488, 2.15365e-05, 1.13584e-08, -5.26378e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d9, d12, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (199.357, 2.2, 1.48749),  # 1
        (-268.981, d2, None),
        (65.581, 2.0, 1.8061),
        (14.158, 6.88, None),
        (-25.359, 2.61, 1.8045),  # 5
        (56.772, 3.48, 1.7552),
        (-25.942, 1.87, None),
        (-12.954, 2.38, 1.8042),
        (-25.472, d9, None),
        (265.85, 4.47, 1.62004),  # 10
        (-16.565, 1.2, 1.8061),
        (-32.133, d12, None),
        (24.895, 6.18, 1.497),
        (-65.356, 3.35, None),
        (84.942, 2.0, 1.497),  # 15
        (338.34, 3.31, None),
        (-32.787, 2.41, 1.8061),
        (-82.105, 7.68, None),
        (-129.084, 3.44, 1.56732),
        (-27.164, 0.2, None),  # 20
        (240.548, 1.4, 1.8061),
        (20.115, 6.9, 1.48749),
        (-42.244, d23, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.66, None),  # 25
        (INF, 3.0, 1.48745),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7548378B2/table-13")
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
