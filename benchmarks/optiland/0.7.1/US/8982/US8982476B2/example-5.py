"""Zoom lens, 12 elements, 11 to 22 mm, f/3.75 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.55  # no value depends on it

POSITIONS = {  # d6, d17, d19
    1: (18.95, 3.18, 4.32),
    2: (9.75, 2.23, 12.88),
    3: (3.0, 1.3, 25.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.80765, 4.7393e-05, 1.2777e-07, 9.2378e-10, 8.014e-12),
    14: (0.0, 0.00012892, 1.0224e-07, -9.3803e-09, -9.8935e-12),
}  # fmt: skip


def rows(d6, d17, d19):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (49.85, 1.6, 1.58313),  # 1
        (8.285, 10.06, None),
        (-60.286, 1.2, 1.72916),
        (19.148, 1.61, None),
        (23.684, 4.13, 1.91082),  # 5
        (-122.962, d6, None),
        (273.075, 1.79, 1.804),
        (-60.345, 3.5, None),
        (INF, 2.0, None),
        (13.521, 3.59, 1.497),  # 10
        (-16.809, 0.8, 1.883),
        (16.281, 0.15, None),
        (13.245, 2.7, 1.58313),
        (-22.565, 0.15, None),
        (438.452, 0.8, 1.883),  # 15
        (8.948, 5.97, 1.66998),
        (-14.546, d17, None),
        (57.281, 0.8, 1.834),
        (17.781, d19, None),
        (149.796, 3.32, 1.48749),  # 20
        (-38.337, 0.8, 1.8),
        (-87.392, 16.0, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8982476B2/example-5")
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
