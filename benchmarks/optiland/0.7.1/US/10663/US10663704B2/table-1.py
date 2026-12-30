"""Zoom lens, 12 elements, 18.4 to 52 mm, f/3.66 to 6. Optiland 0.7.1.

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
    1: (4.6, 0.79731, 4.43546, 15.72774, 14.76587),
    2: (7.99991, 5.94803, 4.0617, 6.29491, 24.109008),
    3: (12.9999, 26.60122, 5.95917, 2.048, 26.720597),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (84.1749, -7.49845e-05, -1.69086e-08, -1.81387e-09, 7.35712e-11),
}  # fmt: skip


def rows(d3, d9, d11, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (43.8295, 1.2, 1.84666),  # 1
        (31.763, 10.0, 1.755),
        (109.2239, d3, None),
        (50.1616, 1.2, 1.90366),
        (12.0806, 6.8, None),  # 5
        (-100.4932, 1.2, 1.8042),
        (32.0847, 0.5, None),
        (22.5028, 4.0, 1.92286),
        (10044.2545, d9, None),
        (-38.446, 1.0, 1.8061),  # 10
        (-83.2624, d11, None),
        (-116.2034, 1.0, 1.8042),
        (-45.1463, 1.2, None),
        (14.8637, 4.0, 1.744),
        (-18.7249, 1.0, 1.84666),  # 15
        (228.654, 0.65, None),
        (INF, 8.5459, None),
        (248.5826, 6.8772, 1.51443),
        (-7.7669, 1.0, 1.8042),
        (-1159.7397, 0.1, None),  # 20
        (33.1411, 3.0, 1.58144),
        (3486.3112, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10663704B2/table-1")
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
lens = build(table, epd=epd, angle=40.37)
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
