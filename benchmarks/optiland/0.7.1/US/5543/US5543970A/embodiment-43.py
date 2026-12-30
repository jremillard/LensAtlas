"""Zoom lens, 7 elements, 6.7 to 37.9 mm, f/1.83 to 2.099. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16
    1: (20.627, 1.65, 6.0, 3.75, 2.910709),
    2: (12.167, 10.109, 2.689, 7.061, 2.912496),
    3: (1.15, 21.127, 4.81, 4.94, 2.912157),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 0.00026272, -7.3085e-07, 2.1844e-07, -7.2289e-09, 1.8247e-10),
    11: (0.0, 5.1455e-05, 2.8732e-06, -2.1825e-07, 6.9571e-09, -7.7985e-11),
    14: (0.0, 0.00022652, 3.2145e-06, -8.3194e-07, 7.6761e-08, -1.9746e-09),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (21.417, 1.3, 1.8335),  # 1
        (15.382, 1.1, None),
        (16.822, 4.2, 1.6968),
        (-9389.667, d4, None),
        (-46.261, 1.0, 1.7545),  # 5
        (6.613, 2.3, None),
        (19.627, 2.2, 1.84666),
        (46.479, d8, None),
        (INF, d9, None),
        (11.299, 3.2, 1.7725),  # 10
        (56.187, 4.5, None),
        (23.422, 1.3, 1.8335),
        (7.795, 3.2, 1.7725),
        (1772.61, d14, None),
        (INF, 5.5, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-43")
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
