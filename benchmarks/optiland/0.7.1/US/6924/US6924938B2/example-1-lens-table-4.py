"""Zoom lens, 11 elements, 5.9 to 23.601 mm, f/2.79 to 3.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d19, d21
    1: (1.0, 15.853, 1.835, 0.998046),
    2: (1.87, 2.751, 7.225, 0.998062),
    3: (19.269, 1.002, 6.494, 0.997482),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (2.46107, -7.2424e-07, -9.0307e-09, 4.96805e-11, -9.91944e-14),
    12: (0.97492, -0.000221645, 4.93689e-07, -3.04146e-07, 1.17057e-08),
    18: (-1.91564, 4.52271e-05, 2.48651e-06, 4.43265e-08, -2.17094e-09),
}  # fmt: skip


def rows(d5, d10, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (41.101, 1.0, 1.84666),  # 1
        (27.44, 3.306, 1.497),
        (100.995, 0.1, None),
        (26.505, 2.824, 1.72916),
        (70.464, d5, None),  # 5
        (28.455, 0.8, 1.883),
        (6.027, 3.779, None),
        (-15.765, 0.8, 1.5168),
        (8.236, 2.599, 1.8061),
        (1529.601, d10, None),  # 10
        (INF, 0.1, None),
        (10.421, 1.809, 1.6779),
        (-29.776, 1.516, None),
        (8.644, 0.8, 1.835),
        (4.195, 2.733, 1.6968),  # 15
        (-7.222, 2.126, 1.8061),
        (6.041, 3.461, None),
        (8.57, 2.475, 1.497),
        (-22.851, d19, None),
        (INF, 1.98, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6924938B2/example-1-lens-table-4")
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
