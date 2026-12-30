"""Zoom lens, 8 elements, 5.15 to 38.82 mm, f/3.03 to 6.08. Optiland 0.7.1.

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
    1: (1.69967, 0.42, 13.98, 4.69, 3.02, 1.05775),
    2: (2.99713, 5.41, 6.46, 4.88, 5.52, 1.05252),
    3: (6.38487, 12.22, 0.68, 20.33, 3.46, 1.05379),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0362105, -3.21235e-05, 4.34339e-06, -1.89145e-07),
    12: (-0.66859, -0.000196155, -3.71688e-05, -2.24966e-06),
    13: (0.0, 0.000187374, -6.47688e-05, 0.0),
    20: (-0.923793, 2.11181e-05, 2.71907e-06, -5.37025e-08),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 0.0, None),  # 1
        (18.275, 0.6, 1.92286),
        (14.029, 2.75, 1.7725),
        (94.141, d4, None),
        (247.891, 0.5, 1.85135),  # 5
        (5.824, 2.65, None),
        (-21.004, 0.4, 1.48749),
        (17.123, 0.1, None),
        (9.825, 1.08, 1.95906),
        (20.517, d10, None),  # 10
        (INF, -0.4, None),
        (4.786, 1.55, 1.76802),
        (-40.494, 0.2, None),
        (INF, 0.0, None),
        (6.204, 0.45, 1.92286),  # 15
        (3.471, 1.0, None),
        (INF, 0.0, None),
        (INF, 1.0, None),
        (INF, d19, None),
        (11.62, 1.71, 1.58313),  # 20
        (-3000.0, d21, None),
        (INF, 0.8, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8643959B2/table-1")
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
lens = build(table, epd=epd, angle=5.7)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
