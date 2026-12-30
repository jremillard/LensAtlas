"""Zoom lens, 12 elements, 18.401 to 52 mm, f/3.64 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17

POSITIONS = {  # entrance pupil diameter, d3, d9, d11, d22
    1: (4.60027, 0.79731, 4.43546, 15.72774, 14.785608),
    2: (7.99981, 5.94803, 4.0617, 6.29491, 23.94102),
    3: (13.0002, 26.60122, 5.95917, 2.048, 27.284784),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (84.1749, -0.000150694, -1.49843e-06, -1.81387e-09, -4.41763e-10),
}  # fmt: skip


def rows(d3, d9, d11, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (45.9725, 1.2, 1.84666),  # 1
        (32.4747, 9.0, 1.755),
        (116.1757, d3, None),
        (30.2911, 1.2, 1.90366),
        (12.6889, 8.0, None),  # 5
        (376.8193, 1.2, 1.8042),
        (17.0572, 1.0, None),
        (17.4828, 4.5, 1.92286),
        (97.6208, d9, None),
        (-46.5874, 1.0, 1.8061),  # 10
        (-216.599, d11, None),
        (-207.7276, 1.0, 1.8042),
        (-89.3144, 1.2, None),
        (13.2573, 3.5, 1.744),
        (-14.407, 0.8, 1.84666),  # 15
        (-245.5609, 2.0, None),
        (INF, 5.7557, None),
        (-72.5541, 8.0, 1.5168),
        (-8.6684, 1.0, 1.816),
        (692.0816, 0.1, None),  # 20
        (36.4834, 2.8, 1.60342),
        (-127.2725, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10663704B2/table-2")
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
lens = build(table, epd=epd, angle=38.66)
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
