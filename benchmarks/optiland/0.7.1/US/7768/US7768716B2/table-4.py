"""Zoom lens, 4 elements, 3.2 to 8.5 mm, f/2.8 to 5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3

POSITIONS = {  # entrance pupil diameter, d2, d7
    1: (1.14286, 3.95, 2.01),
    2: (1.38889, 2.1, 3.35),
    3: (1.63462, 0.78, 5.88),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (3.5169, -0.021335, 0.0063053, -0.00054714),
    2: (2.9441, -0.03089, 0.008085, -0.0007381),
    4: (-1.4468, 0.0043351, 0.0010293, -0.0019064),
    5: (-0.1228, 0.047204, -0.015997, 0.0028091),
    7: (-0.6647, -0.032923, 0.073056, -0.029607),
    8: (-2.1618, 0.021542, -0.0063161, 0.00045745),
}  # fmt: skip


def rows(d2, d7):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-6.323, 0.44, 1.497),  # 1
        (4.922, d2, None),
        (INF, 0.27, None),
        (1.844, 0.9, 1.51633),
        (-2.442, 0.39, None),  # 5
        (40.886, 0.71, 1.60687),
        (1.55, d7, None),
        (-15.137, 1.1, 1.52542),
        (-2.831, 0.2, None),
        (INF, 0.5, 1.51633),  # 10
        (INF, 0.5, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7768716B2/table-4")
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
lens = build(table, epd=epd, angle=38.0)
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
