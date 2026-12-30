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
    1: (8.3901, 5.5373, 1.1918, 1.296039),
    2: (4.5857, 8.0845, 1.5797, 1.292337),
    3: (1.9438, 11.5657, 2.1946, 1.285689),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.6183, 0.0023437, -2.5255e-05, 1.3291e-06, -2.4888e-08, 0.0),
    8: (-11.989, -0.00059392, -2.3794e-06, -2.1852e-05, 4.1862e-06, -4.0463e-08),
    10: (-0.8053, -0.0025233, 0.00018404, -6.3191e-05, 1.4688e-05, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (35.417, 1.0, 1.816),  # 1
        (3.854, 1.52, None),
        (6.588, 1.9, 1.847),
        (14.723, d4, None),
        (INF, 0.5, None),  # 5
        (6.869, 1.72, 1.806),
        (-31.284, 0.2, None),
        (8.83, 1.28, 1.497),
        (-3.798, 0.5, 1.583),
        (3.494, 0.8, None),  # 10
        (-60.314, 1.0, 1.816),
        (-9.862, d12, None),
        (15.953, 1.4, 1.729),
        (-29.669, d14, None),
        (INF, 0.0, None),  # 15
        (INF, 2.7, 1.516),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6646815B2/example-4")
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
