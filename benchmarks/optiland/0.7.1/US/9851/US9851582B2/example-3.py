"""Zoom lens, 12 elements, 10.82 to 50.14 mm, f/2.06 to 2.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d14, d22, d24
    1: (5.25243, 0.97, 19.99, 13.42, 5.73, 11.24),
    2: (10.2189, 11.85, 9.1, 4.44, 7.98, 17.97),
    3: (18.3663, 19.11, 1.85, 3.11, 5.88, 21.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-2.96251, 5.61609e-05, -1.4837e-07, 1.11808e-09, -1.64773e-14),
    16: (-39.8851, -7.23135e-06, 1.29213e-07, 2.28035e-10, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d22, d24):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (54.772, 1.79, 1.85478),  # 1
        (30.857, 7.43, 1.497),
        (226.066, 0.17, None),
        (32.737, 5.61, 1.804),
        (150.152, d5, None),  # 5
        (299.071, 1.02, 1.83481),
        (12.332, 4.56, None),
        (-1004.015, 0.76, 1.6779),
        (32.378, 3.03, None),
        (-23.635, 1.81, 1.48749),  # 10
        (485.846, 0.17, None),
        (39.503, 2.03, 1.95906),
        (1587.304, d13, None),
        (INF, d14, None),
        (16.911, 5.5, 1.61272),  # 15
        (-55.232, 5.53, None),
        (37.723, 0.6, 1.80809),
        (14.941, 8.71, None),
        (24.258, 4.63, 1.49782),
        (-21.73, 0.93, None),  # 20
        (-18.52, 0.73, 1.78472),
        (-31.451, d22, None),
        (45.599, 2.27, 1.497),
        (-219.269, d24, None),
        (INF, 2.78, 1.51633),  # 25
        (INF, 1.0, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9851582B2/example-3")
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
lens = build(table, epd=epd, angle=36.9)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
lens = build(table, epd=epd, angle=16.8)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
lens = build(table, epd=epd, angle=9.16)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
