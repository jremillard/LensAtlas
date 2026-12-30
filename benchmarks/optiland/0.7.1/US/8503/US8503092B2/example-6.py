"""Zoom lens, 10 elements, 9.06 to 25.4 mm, f/2.89 to 5.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, d6, d7, d17, d23
    1: (3.13123, 15.59672, 9.1398, 10.12093, 0.686861),
    2: (4.37083, 0.88573, 6.57143, 20.19647, 0.686912),
    3: (4.99191, 0.76426, 1.2, 29.1761, 0.686797),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-0.5005, 8.0057e-06, 1.102e-07),
    8: (0.0, -4.1839e-05, -9.3092e-08),
    18: (0.0, 2.0951e-06, 7.8347e-08),
}  # fmt: skip


def rows(d6, d7, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (39.6181, 1.5, 1.8061),  # 1
        (9.3068, 6.5, None),
        (147.3117, 1.0, 1.729157),
        (23.4401, 1.5, None),
        (19.9275, 3.3, 1.805181),  # 5
        (96.4018, d6, None),
        (INF, d7, None),
        (27.4568, 0.7, 1.592014),
        (10.6595, 2.5, 1.618),
        (-32.0304, 1.0, None),  # 10
        (INF, 0.8, None),
        (9.0348, 2.9, 1.772499),
        (507.9539, 1.0, 1.800999),
        (8.2208, 1.2, None),
        (82.7249, 1.0, 1.882997),  # 15
        (7.6793, 3.0, 1.49782),
        (-14.939, d17, None),
        (49.5815, 2.7, 1.603001),
        (-92.9175, 3.0, None),
        (INF, 1.59, 1.51633),  # 20
        (INF, 1.0, None),
        (INF, 0.7, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8503092B2/example-6")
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
lens = build(table, epd=epd, angle=44.6532)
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
