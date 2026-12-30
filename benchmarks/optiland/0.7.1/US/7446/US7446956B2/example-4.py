"""Zoom lens, 7 elements, 4.81 to 16.5 mm, f/2.92 to 5.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d12, d16
    1: (1.20251, 15.99055, 5.19942, 0.52497),
    2: (2.20001, 7.0129, 10.17688, 0.524859),
    3: (4.12501, 1.96231, 19.78252, 0.524437),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.85, 0.00019105, 5.5418e-06, -1.6035e-07, 2.3279e-09),
    3: (0.83, -3.1485e-05, 0.0, 0.0, 0.0),
    6: (-0.577, 1.4738e-05, 0.0, 0.0, 0.0),
    13: (0.5525, -9.6634e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (58.0, 1.1, 1.8208),  # 1
        (4.6965, 2.45, None),
        (10.8719, 1.75, 1.9068),
        (28.4117, d4, None),
        (INF, 0.4, None),  # 5
        (5.8878, 1.6, 1.6935),
        (177.6627, 0.3, None),
        (9.8962, 1.75, 1.816),
        (-11.1646, 0.6, 1.90366),
        (4.3404, 0.7, None),  # 10
        (11.7963, 1.3, 1.60738),
        (-28.0907, d12, None),
        (9.7, 1.7, 1.49782),
        (49.4505, 3.00784, None),
        (INF, 0.5, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7446956B2/example-4")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
lens = build(table, epd=epd, angle=38.7)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
