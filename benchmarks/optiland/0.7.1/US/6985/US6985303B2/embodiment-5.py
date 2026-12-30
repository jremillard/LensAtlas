"""Zoom lens, 18 elements, 4.46 to 60.6 mm, f/1.66 to 2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d13, d19, d35
    1: (0.81, 56.18, 2.31, 8.259533),
    2: (22.79, 27.39, 9.13, 8.264316),
    3: (31.86, 8.52, 18.92, 8.29293),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    31: (0.0, -9.5794e-06, 1.178e-07, -7.2785e-10, 8.3737e-12),
}  # fmt: skip


def rows(d6, d13, d19, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (288.49, 1.8, 1.84665),  # 1
        (45.47, 5.32, None),
        (103.06, 6.25, 1.603),
        (-103.06, 0.1, None),
        (40.39, 6.95, 1.7725),  # 5
        (-564.06, d6, None),
        (65.87, 0.8, 1.8348),
        (15.47, 2.7, None),
        (-84.01, 0.8, 1.8348),
        (51.25, 2.03, None),  # 10
        (-21.05, 0.8, 1.8348),
        (11.67, 4.98, 1.80517),
        (-63.2, d13, None),
        (INF, 2.0, None),
        (-88.23, 7.35, 1.71299),  # 15
        (-13.62, 0.8, 1.84665),
        (-23.8, 0.1, None),
        (37.65, 2.72, 1.816),
        (-387.6, d19, None),
        (-32.34, 0.8, 1.804),  # 20
        (11.48, 5.45, 1.84665),
        (68.06, 8.37, None),
        (-74.57, 3.62, 1.8348),
        (74.57, 1.0, None),
        (23.78, 0.8, 1.8348),  # 25
        (13.86, 8.21, 1.53171),
        (-32.68, 0.11, None),
        (64.57, 1.0, 1.84665),
        (15.95, 5.46, 1.618),
        (-60.55, 0.1, None),  # 30
        (158.8, 3.33, 1.497),
        (-29.86, 0.0, None),
        (INF, 21.0, 1.70154),
        (INF, 6.75, 1.51633),
        (INF, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985303B2/embodiment-5")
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
