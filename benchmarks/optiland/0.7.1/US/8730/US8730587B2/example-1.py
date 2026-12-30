"""Zoom lens, 13 elements, 4.143 to 47.02 mm, f/1.83 to 2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d12, d17, d22
    1: (2.26189, 0.7, 28.277, 19.16483, 1.97117),
    2: (6.17006, 17.80941, 11.17465, 12.60927, 8.52073),
    3: (16.5288, 27.17715, 1.79985, 6.8054, 14.3306),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00013796, -3.4249e-06, 7.1817e-10),
    9: (0.0, -0.00027228, -4.6717e-06, 3.7336e-08),
    14: (0.0, -0.00011404, -1.0637e-06, 5.9473e-10),
    15: (0.0, 7.6388e-05, -9.1278e-07, 0.0),
    24: (0.0, 0.00029911, -9.6034e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d17, d22):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (52.1523, 1.3, 1.84666),  # 1
        (32.6, 9.3, 1.497),
        (600.0, 0.15, None),
        (32.822, 5.6, 1.72916),
        (110.0, d5, None),  # 5
        (150.0, 1.1, 1.7725),
        (6.8228, 4.6938, None),
        (-17.6865, 1.1, 1.53368),
        (-200.0, 0.3922, None),
        (-27.0451, 1.0, 1.59282),  # 10
        (28.3556, 2.5, 1.94594),
        (-81.3172, d12, None),
        (INF, 0.7, None),
        (11.6202, 3.2, 1.53368),
        (-19.73, 0.2, None),  # 15
        (35.8407, 0.7, 1.84666),
        (12.8354, d17, None),
        (22.98, 3.4, 1.762),
        (-37.4988, 0.15, None),
        (13.6117, 3.9, 1.58313),  # 20
        (-24.5294, 0.7, 1.80518),
        (12.9572, d22, None),
        (21.2494, 2.0, 1.53368),
        (-36.3228, 2.7, None),
        (INF, 1.0, 1.51633),  # 25
        (INF, 0.3, None),
        (INF, 0.7, 1.51633),
        (INF, 0.4964, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8730587B2/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=37.7)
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
