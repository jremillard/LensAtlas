"""Zoom lens, 10 elements, 4.8 to 33.596 mm, f/3.17 to 5.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d3, d8, d14, d16
    1: (1.51223, 0.4, 8.35272, 2.59985, 3.41096),
    2: (2.77275, 5.98091, 3.66384, 7.50935, 3.35519),
    3: (5.61806, 11.98433, 0.7, 13.73158, 1.4963),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.1391e-05, 5.1473e-07, 4.092e-09, 0.0),
    2: (0.0, -9.2193e-05, 9.4839e-07, -9.06e-09, 0.0),
    3: (0.0, -4.6044e-05, 1.955e-06, -1.0651e-08, 2.1481e-11),
    6: (33.6337, -0.0013121, -8.3098e-06, -9.1876e-06, 3.5975e-07),
    7: (0.0, -0.00040609, -0.0001418, 0.0, 0.0),
    8: (0.0, -0.0024719, 6.6484e-06, -3.3473e-06, 0.0),
    10: (0.0506, -0.0031629, -6.901e-05, -3.1667e-05, -3.8409e-06),
    11: (-6.1104, -0.0033678, 7.4962e-05, -5.0123e-05, 0.0),
    17: (0.0, -0.0012383, 2.6812e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (11.4663, 0.1, 1.67233),  # 1
        (8.9239, 3.2438, 1.53071),
        (80.2135, d3, None),
        (79.3433, 0.7, 1.883),
        (4.1306, 2.1, None),  # 5
        (-25.9148, 0.7, 1.67233),
        (-5.8875, 0.8, 1.53071),
        (-126.3265, d8, None),
        (INF, -0.3, None),
        (5.7632, 1.8182, 1.58313),  # 10
        (-6.6203, 0.1, None),
        (7.6392, 1.5965, 1.6968),
        (-9.8103, 0.3, 1.69895),
        (3.3939, d14, None),
        (-13.6893, 1.5, 1.53071),  # 15
        (-7.9621, d16, None),
        (17.788, 1.2, 1.53071),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5518, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8472124B2/example-5")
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
lens = build(table, epd=epd, angle=42.8)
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
