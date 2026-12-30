"""Zoom lens, 8 elements, 5.1452 to 24.2585 mm, f/3.41052 to 5.79994. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8

POSITIONS = {  # entrance pupil diameter, d3, d7, d13, d15, d17
    1: (1.50863, 0.5, 13.8101, 1.9866, 5.6076, 0.505521),
    2: (2.646, 6.6859, 5.3033, 5.4671, 5.985, 0.486701),
    3: (4.18254, 13.0642, 1.45, 13.9039, 2.5132, 0.490134),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.11763e-05, 6.04108e-08, -1.62005e-09, 1.29352e-11),
    4: (0.0, 0.000215031, -2.51196e-06, 2.01524e-08, -1.35791e-10),
    5: (-4.10516, 0.00258676, -6.56085e-05, 2.01499e-06, -2.78095e-08),
    9: (-0.32526, -0.000237329, 2.53317e-06, -3.12721e-07, 2.49143e-07),
    14: (0.0, -6.65976e-05, 2.09044e-05, -1.09796e-06, 2.33315e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (52.01161, 0.7, 2.14422),  # 1
        (30.29174, 2.7, 1.883),
        (-68.93172, d3, None),
        (-29.25016, 0.9, 1.85976),
        (5.57991, 1.2935, None),  # 5
        (7.75524, 1.7, 1.94595),
        (15.81911, d7, None),
        (INF, 0.0, None),
        (4.81042, 2.5, 1.85976),
        (-18.28238, 0.4, 1.84666),  # 10
        (4.1897, 0.6, None),
        (29.63278, 1.7, 1.883),
        (-13.26513, d13, None),
        (-100.1702, 1.8, 1.58913),
        (-12.44993, d15, None),  # 15
        (INF, 1.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8488252B2/example-i-4")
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
lens = build(table, epd=epd, angle=39.6446)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
