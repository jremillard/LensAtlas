"""Zoom lens, 14 elements, 18 to 48 mm, f/2.94 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.9  # no value depends on it

POSITIONS = {  # d6, d11, d17, d19, d22, d25
    1: (32.02, 1.32, 6.95, 14.74, 0.49, 40.933097),
    2: (11.11, 22.23, 3.59, 9.74, 8.85, 40.922934),
    3: (3.37, 29.97, 2.42, 4.14, 15.61, 40.94204),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (2.99107, 2.16207e-06, 4.17797e-10, -8.79919e-13, 1.00331e-15, -2.48813e-19),
    18: (0.0, -1.25438e-05, 3.43408e-08, -5.6488e-10, 4.07328e-12, -1.08661e-14),
}  # fmt: skip


def rows(d6, d11, d17, d19, d22, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (100.823, 2.7, 1.53775),  # 1
        (27.752, 31.15, None),
        (-150.39, 1.5, 1.729157),
        (57.57, 0.72, None),
        (56.104, 8.21, 1.658441),  # 5
        (-1072.608, d6, None),
        (238.625, 5.88, 1.620411),
        (-33.607, 1.35, 1.761821),
        (-61.887, 0.2, None),
        (47.633, 4.36, 1.43875),  # 10
        (-169.496, d11, None),
        (INF, 1.71, None),
        (-58.082, 0.8, 1.696797),
        (29.77, 1.79, 1.95906),
        (53.667, 1.95, None),  # 15
        (-24.477, 1.2, 1.51633),
        (40.606, d17, None),
        (32.752, 6.62, 1.496999),
        (-32.73, d19, None),
        (76.09, 0.97, 1.785896),  # 20
        (38.996, 9.33, 1.496999),
        (-36.584, d22, None),
        (38.989, 10.1, 1.496999),
        (-26.754, 0.9, 1.91082),
        (-399.882, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9904044B2/embodiment-3")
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
