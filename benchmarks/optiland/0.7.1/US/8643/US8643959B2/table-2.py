"""Zoom lens, 8 elements, 5.16 to 39 mm, f/3.28 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11

POSITIONS = {  # entrance pupil diameter, d4, d10, d16, d18, d20
    1: (1.57317, 0.4, 16.84, 4.47, 4.67, 1.45607),
    2: (2.83059, 4.38, 5.98, 2.81, 10.56, 1.46007),
    3: (6.41447, 14.59, 0.83, 14.9, 10.17, 1.46455),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-1.40887, 0.00098713, -1.25523e-06, 1.88112e-08),
    13: (-129.108, 2.22366e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 0.0, None),  # 1
        (20.269, 0.45, 1.92286),
        (15.575, 2.0, 1.7725),
        (109.116, d4, None),
        (221.12, 0.4, 1.883),  # 5
        (6.105, 2.75, None),
        (-12.882, 0.4, 1.883),
        (-108.916, 0.1, None),
        (17.878, 1.2, 1.95906),
        (-138.781, d10, None),  # 10
        (INF, -0.4, None),
        (4.542, 1.75, 1.58313),
        (-38.384, 0.2, None),
        (4.916, 0.6, 1.95906),
        (3.317, 1.4, None),  # 15
        (INF, d16, None),
        (17.996, 1.05, 1.51633),
        (-266.369, d18, None),
        (INF, 0.8, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8643959B2/table-2")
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
lens = build(table, epd=epd, angle=5.67)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
