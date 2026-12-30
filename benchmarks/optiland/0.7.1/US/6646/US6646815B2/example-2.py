"""Zoom lens, 8 elements, 5.42 to 10.3 mm, f/2.9 to 3.92. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12, d16, d18
    1: (9.0323, 4.1301, 1.1918, 1.301343),
    2: (4.7083, 8.4333, 1.0422, 1.301905),
    3: (1.9438, 10.4009, 2.1946, 1.302172),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.9887, 0.0020003, -4.1864e-05, 1.111e-06, -1.7325e-08, 0.0),
    6: (-0.36931, -0.000287, 3.5994e-05, -2.7362e-07, 7.0024e-07, -6.134e-08),
    16: (-9.6168, 8.0582e-05, -7.8746e-07, 1.197e-07, -6.9046e-09, -7.3177e-08),
}  # fmt: skip


def rows(d4, d12, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (130.04, 1.0, 1.816),  # 1
        (4.234, 1.6, None),
        (8.024, 1.9, 1.847),
        (29.05, d4, None),
        (INF, 0.5, None),  # 5
        (5.949, 1.7, 1.806),
        (164.163, 0.2, None),
        (8.546, 1.1, 1.773),
        (-32.176, 0.55, 1.847),
        (4.086, 0.95, None),  # 10
        (-32.17, 1.0, 1.816),
        (-11.095, d12, None),
        (27.406, 1.4, 1.729),
        (-16.346, 0.5, None),
        (-21.806, 1.0, 1.497),  # 15
        (-21.809, d16, None),
        (INF, 2.7, 1.516),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6646815B2/example-2")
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
out["f_group3"] = focal_length(build(table[12:16], first=13))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
