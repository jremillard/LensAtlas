"""Zoom lens, 8 elements, 5.15 to 38.72 mm, f/3.34 to 6.6. Optiland 0.7.1.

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
    1: (1.54192, 0.34, 17.0, 0.15, 6.82, 1.05876),
    2: (2.49169, 6.36, 9.65, 5.44, 7.21, 1.06021),
    3: (5.86667, 15.73, 1.52, 21.85, 5.72, 1.07358),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.358713, 9.41505e-05, 5.22965e-06, 5.9267e-08),
    12: (-0.937765, 0.000123083, -2.51504e-05, -1.80171e-06),
    13: (0.0, -0.000180904, -4.44899e-05, 0.0),
    20: (-2.31052, 0.000476104, -2.96333e-06, 5.57163e-08),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 0.0, None),  # 1
        (22.744, 0.6, 1.92286),
        (17.837, 2.94, 1.7725),
        (174.904, d4, None),
        (222.422, 0.5, 1.85135),  # 5
        (5.302, 2.8, None),
        (96.286, 0.4, 1.48749),
        (21.625, 0.1, None),
        (9.622, 1.19, 1.95906),
        (18.121, d10, None),  # 10
        (INF, -0.4, None),
        (5.358, 1.53, 1.76802),
        (-1173.342, 0.2, None),
        (INF, 0.0, None),
        (6.827, 0.45, 1.92286),  # 15
        (3.876, 1.0, None),
        (INF, 0.0, None),
        (INF, 1.0, None),
        (INF, d19, None),
        (7.777, 1.99, 1.58313),  # 20
        (21.526, d21, None),
        (INF, 0.8, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8643959B2/table-5")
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
lens = build(table, epd=epd, angle=5.72)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
