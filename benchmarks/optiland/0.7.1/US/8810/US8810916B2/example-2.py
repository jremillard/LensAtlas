"""Zoom lens, 7 elements, 8.73 to 26.18 mm, f/2.71 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d12, d14
    1: (3.2214, 17.22, 5.67, 2.03),
    2: (4.44706, 6.52, 12.75, 1.69),
    3: (5.6913, 0.42, 24.6, 0.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.41027e-05, 3.65278e-06, -3.59831e-08, 0.0),
    2: (-1.09, -0.000142128, 3.91563e-06, -4.13785e-09, -5.33872e-10),
    6: (-0.977, -4.13838e-05, -7.7601e-06, 4.17479e-07, -1.40246e-08),
    7: (0.0, 0.000117035, -9.7382e-06, 4.5751e-07, -1.48664e-08),
    12: (0.0, -0.000123629, -1.32056e-06, -2.93566e-08, 0.0),
    14: (0.0, 0.000724038, -2.94898e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-15.222, 0.84, 1.85135),  # 1
        (15.602, 1.6, None),
        (57.141, 2.14, 1.92286),
        (-38.844, d4, None),
        (INF, 0.42, None),  # 5
        (10.05, 2.95, 1.6779),
        (-21.329, 0.14, None),
        (14.187, 2.95, 1.62041),
        (55.76, 1.0, 1.80518),
        (5.928, 5.48, None),  # 10
        (-152.754, 2.95, 1.58313),
        (-14.16, d12, None),
        (-20.078, 1.58, 1.58313),
        (-9.331, d14, None),
        (INF, 1.12, 1.51633),  # 15
        (INF, 1.22, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8810916B2/example-2")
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
lens = build(table, epd=epd, angle=35.935)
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
