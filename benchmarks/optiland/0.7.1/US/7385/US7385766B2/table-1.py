"""Zoom lens, 12 elements, 1 to 14.1 mm, f/2.86 to 4.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d17, d24
    1: (0.169, 7.929, 1.44, 1.635, 0.15166),
    2: (3.172, 3.619, 0.901, 2.765, 0.166699),
    3: (6.61, 0.488, 1.789, 2.051, 0.492211),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -0.00822452, 0.000406029, 0.000755149, -0.00170743),
    20: (0.0, -0.00414312, -0.0041183, 0.00343414, -0.00100723),
}  # fmt: skip


def rows(d5, d11, d14, d17, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (12.3535, 0.272, 1.90366),  # 1
        (6.6271, 0.956, 1.497),
        (-68.6237, 0.038, None),
        (6.2777, 0.798, 1.603),
        (33.5232, d5, None),  # 5
        (33.5232, 0.113, 1.883),
        (1.9369, 0.744, None),
        (-5.588, 0.131, 1.755),
        (5.9909, 0.188, None),
        (4.3925, 0.349, 1.94596),  # 10
        (27.3383, d11, None),
        (INF, 0.225, None),
        (4.5071, 0.197, 1.58313),
        (79.4707, d14, None),
        (25.1784, 0.28, 1.6968),  # 15
        (-1.9802, 0.075, 1.7552),
        (-4.1042, d17, None),
        (23.4952, 0.094, 1.883),
        (2.8167, 0.282, None),
        (3.0357, 0.563, 1.8208),  # 20
        (-2.1723, 0.094, 1.76182),
        (-16.5286, 1.668, None),
        (INF, 0.391, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7385766B2/table-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
