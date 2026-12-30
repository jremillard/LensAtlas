"""Zoom lens, 8 elements, 5.15 to 48.5 mm, f/2.51 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d4, d10, d19, d21, d23
    1: (2.05179, 0.38, 14.65, 4.76, 3.33, 1.04951),
    2: (3.57483, 5.19, 7.13, 5.38, 5.78, 1.04588),
    3: (7.97697, 11.96, 0.69, 27.67, 3.35, 1.06887),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0275945, 5.52482e-05, -8.02334e-08, 5.80968e-08),
    12: (-0.625371, -9.23742e-05, -3.73035e-06, -7.07523e-07),
    13: (0.0, 0.00033705, -1.58765e-05, 0.0),
    20: (-0.670977, 1.54497e-05, 6.72109e-07, 1.55464e-08),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 0.0, None),  # 1
        (19.39, 0.6, 1.92286),
        (14.802, 2.75, 1.7725),
        (160.996, d4, None),
        (546.228, 0.5, 1.85135),  # 5
        (6.131, 2.65, None),
        (-19.955, 0.4, 1.48749),
        (14.333, 0.1, None),
        (9.714, 1.08, 1.95906),
        (20.563, d10, None),  # 10
        (INF, -0.4, None),
        (4.673, 1.6, 1.76802),
        (-59.081, 0.2, None),
        (INF, 0.0, None),
        (6.356, 0.45, 1.92286),  # 15
        (3.482, 1.0, None),
        (INF, 0.0, None),
        (INF, 1.0, None),
        (INF, d19, None),
        (11.655, 1.72, 1.58313),  # 20
        (-1538.632, d21, None),
        (INF, 0.8, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8643959B2/table-3")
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
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, angle=4.57)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
