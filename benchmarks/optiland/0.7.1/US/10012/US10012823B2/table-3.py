"""Zoom lens, 8 elements, 2.4 to 11.85 mm, f/1.49 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8

POSITIONS = {  # entrance pupil diameter, d2, d7, d15, d17
    1: (1.61074, 0.47, 14.78, 1.5, 2.62733),
    2: (3.79, 8.22, 4.25, 4.28, 2.62156),
    3: (4.74, 8.56, 1.13, 7.05, 2.63012),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.000160374, -2.24295e-06, -3.44704e-08, 1.45425e-09, 0.0),
    2: (0.0, -0.000181935, -3.84578e-06, 9.03256e-08, 0.0, 0.0),
    9: (0.0, -0.00114243, -5.74163e-05, 5.55308e-06, -3.7731e-07, -3.43206e-09),
    10: (0.0, 0.00112743, -3.383e-05, 5.23239e-06, -3.2666e-07, 0.0),
}  # fmt: skip


def rows(d2, d7, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (12.887, 1.5, 1.55332),  # 1
        (48.829, d2, None),
        (80.64, 0.4, 1.90043),
        (5.862, 2.79, None),
        (-5.447, 0.4, 1.54814),  # 5
        (24.139, 0.8, 1.95906),
        (-25.441, d7, None),
        (INF, -0.35, None),
        (4.435, 2.15, 1.55332),
        (-16.222, 0.15, None),  # 10
        (7.682, 0.85, 1.883),
        (11.58, 0.4, 1.80518),
        (3.452, 1.59, None),
        (5.862, 1.96, 1.437),
        (-7.769, d15, None),  # 15
        (INF, 0.8, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10012823B2/table-3")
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
lens = build(table, epd=epd, angle=43.2)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, angle=12.1)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, angle=7.7)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
