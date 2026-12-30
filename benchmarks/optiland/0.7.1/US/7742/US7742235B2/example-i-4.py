"""Zoom lens, 6 elements, 4.75 to 16.6234 mm, f/2.89092 to 6.01488. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d10, d12, d14
    1: (1.64308, 13.0581, 2.7747, 4.0755, 0.895776),
    2: (2.20297, 5.7304, 8.9965, 2.8996, 0.868872),
    3: (2.76371, 1.356, 18.0063, 1.1907, 0.906162),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.1479, 0.000584081, -1.59129e-05, 9.35039e-07, -1.00059e-09, -8.10532e-10, 1.45996e-11),
    3: (0.0, 0.000102754, -7.33764e-06, 2.78746e-07, 1.42049e-08, -9.12058e-10, 1.51972e-11),
    6: (-0.222393, -0.000344968, 4.67676e-06, -2.18334e-06, 1.50099e-07, 0.0, 0.0),
    11: (0.0, 0.000142464, -3.98955e-05, -5.82163e-07, 0.0, 0.0, 0.0),
    12: (0.0, 0.000502376, -4.01397e-05, -2.26263e-06, 1.08415e-07, -1.81695e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (45.16232, 1.0, 2.0006),  # 1
        (5.19498, 1.2617, None),
        (9.00525, 1.6, 2.14),
        (22.62464, d4, None),
        (INF, 0.35, None),  # 5
        (4.42304, 2.5, 1.80359),
        (-13.01458, 0.4, 1.80518),
        (3.87009, 0.4769, None),
        (15.94168, 1.1441, 1.7725),
        (-15.94168, d10, None),  # 10
        (34.991, 1.52, 1.66547),
        (-16.75451, d12, None),
        (INF, 0.78, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7742235B2/example-i-4")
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
lens = build(table, epd=epd, angle=38.207)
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
