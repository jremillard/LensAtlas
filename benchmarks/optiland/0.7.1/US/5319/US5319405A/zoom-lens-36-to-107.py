"""Zoom lens, 7 elements, 35.78 to 107 mm, f/2.8 to 6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (28.83, 6.74, 18.290767),
    2: (12.29, 5.53, 29.778687),
    3: (0.24, 1.9, 64.21645),
}

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (0.0, 2.978e-05, -5.434e-06, -6.943e-06, 8.968e-08, -2.661e-08, -5.298e-10, 4.975e-11, 2.249e-12, -2.905e-13, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, -0.03497, 2.158e-05, -5.938e-05, 7.697e-07, -1.356e-08, -2.059e-08, -5.547e-10, 1.551e-10, 4.771e-12, 0.0, -3.289e-13, 0.0, 1.87e-15, 0.0, -8.291e-19),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-105.5, 1.97, 1.72),  # 1
        (32.25, 0.56, None),
        (22.77, 3.11, 1.68893),
        (39.83, d4, None),
        (41.72, 3.2, 1.57135),  # 5
        (-58.47, 0.2, None),
        (17.08, 3.29, 1.57135),
        (86.35, 1.93, None),
        (-54.28, 3.14, 1.84666),
        (20.02, 0.79, None),  # 10
        (37.61, 4.32, 1.68893),
        (-27.42, 1.64, None),
        (INF, d13, None),
        (-30.0, 4.81, 1.68893),
        (-16.25, 3.26, None),  # 15
        (-70.84, 1.74, 1.66672),
        (-71.15, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5319405A/zoom-lens-36-to-107")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
