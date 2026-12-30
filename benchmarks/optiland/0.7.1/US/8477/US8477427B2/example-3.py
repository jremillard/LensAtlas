"""Zoom lens, 8 elements, 10 to 27 mm, f/3.47 to 5.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (20.78385, 13.98095, 2.400407),
    2: (10.15898, 19.49597, 2.400629),
    3: (0.71465, 32.73202, 2.401413),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4094, 1.4085e-05, 1.0271e-07, -3.6073e-10, 5.9656e-12),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (28.1906, 1.0, 1.76802),  # 1
        (8.3114, 5.678, None),
        (65.2135, 1.0, 1.64),
        (21.2771, 2.7043, None),
        (16.8342, 2.0978, 1.84666),  # 5
        (28.4975, d6, None),
        (19.3977, 1.5319, 1.755),
        (-67.033, 1.0, None),
        (INF, 1.0, None),
        (16.7695, 2.3518, 1.603),  # 10
        (-14.6803, 6.0, 1.883),
        (13.0479, 0.5, None),
        (32.6939, 1.0, 1.801),
        (9.1397, 3.9018, 1.6779),
        (-16.5906, d15, None),  # 15
        (INF, 3.57, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8477427B2/example-3")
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
