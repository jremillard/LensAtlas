"""Zoom lens, 7 elements, 5.42 to 10.3 mm, f/2.9 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d12, d14, d17
    1: (7.88, 4.8479, 1.1918, 1.303944),
    2: (4.365, 7.654, 1.4185, 1.297853),
    3: (1.9438, 10.5478, 2.1946, 1.302116),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.5993, 0.0024237, -2.8829e-05, 1.5751e-06, -3.4281e-08, 0.0),
    6: (-0.447202, -0.00026399, -1.9644e-05, -2.0705e-07, 6.3162e-07, -7.3177e-08),
}  # fmt: skip


def rows(d4, d12, d14, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (38.176, 1.0, 1.816),  # 1
        (3.774, 1.54, None),
        (6.52, 1.9, 1.847),
        (14.47, d4, None),
        (INF, 0.5, None),  # 5
        (5.912, 1.7, 1.806),
        (-103.932, 0.2, None),
        (8.372, 1.1, 1.773),
        (-31.181, 0.55, 1.847),
        (3.956, 0.95, None),  # 10
        (-60.314, 1.0, 1.816),
        (-11.999, d12, None),
        (21.816, 1.4, 1.729),
        (-21.83, d14, None),
        (INF, 0.0, None),  # 15
        (INF, 2.7, 1.516),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6646815B2/example-1")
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
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_group1"] = focal_length(build(table[0:4], first=1))
out["f_group2"] = focal_length(build(table[5:12], first=6))
out["f_group3"] = focal_length(build(table[12:14], first=13))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
