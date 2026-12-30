"""Zoom lens, 8 elements, 2.19 to 8.79 mm, f/1.45 to 2.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d2, d8, d9, d16, d18
    1: (1.51034, 0.49, 7.96, 4.12, 2.0, 1.39589),
    2: (3.02674, 6.65, 1.8, 2.12, 4.0, 1.40233),
    3: (3.43359, 7.46, 0.99, 0.12, 6.0, 1.40459),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -0.00152668, -2.88651e-05, 6.86983e-07, -3.1513e-08, -1.68919e-08),
    11: (0.0, 0.00150995, -3.93642e-05, 6.11169e-06, -3.77849e-07, 0.0),
}  # fmt: skip


def rows(d2, d8, d9, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (17.144, 1.63, 1.48749),  # 1
        (-98.375, d2, None),
        (-52.374, 0.4, 1.72825),
        (3.958, 1.9, None),
        (-6.767, 0.4, 1.60311),  # 5
        (27.157, 0.29, None),
        (14.121, 0.98, 1.95906),
        (-43.909, d8, None),
        (INF, d9, None),
        (4.282, 2.23, 1.55332),  # 10
        (-10.588, 0.15, None),
        (6.209, 1.29, 1.6968),
        (-25.91, 0.4, 1.90366),
        (3.358, 0.81, None),
        (6.084, 1.56, 1.497),  # 15
        (-7.195, d16, None),
        (INF, 0.8, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10012823B2/table-2")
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
lens = build(table, epd=epd, angle=44.1)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, angle=15.5)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, angle=10.1)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
