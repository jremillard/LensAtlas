"""Zoom lens, 13 elements, 4.027 to 45.43 mm, f/1.85 to 2.82. Optiland 0.7.1.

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
    1: (2.17761, 0.7, 30.787, 18.23547, 2.62653),
    2: (5.97616, 19.78246, 11.75238, 12.37137, 8.43863),
    3: (16.1369, 29.85, 1.637, 6.16873, 14.69327),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00042787, 7.8053e-06, 3.9279e-09),
    9: (0.0, -0.00061721, 9.3376e-06, -3.7342e-08),
    14: (0.0, -9.3961e-05, 1.037e-07, 0.0),
    15: (0.0, 8.9752e-05, 0.0, 0.0),
    23: (0.0, -0.00041583, 0.0, 0.0),
    24: (0.0, 0.00012097, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d17, d22):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (63.5683, 1.2, 1.84666),  # 1
        (37.1184, 8.8, 1.497),
        (-1121.9823, 0.15, None),
        (33.7332, 5.2, 1.72916),
        (96.3714, d5, None),  # 5
        (296.013, 1.1, 1.72916),
        (7.4617, 3.4724, None),
        (38.0001, 1.1, 1.53368),
        (19.3797, 2.0528, None),
        (-13.4317, 1.0, 1.59282),  # 10
        (39.8641, 2.2, 1.94595),
        (-52.1009, d12, None),
        (INF, 0.7, None),
        (14.209, 3.2, 1.53368),
        (-16.1843, 0.2, None),  # 15
        (336.2294, 0.7, 1.84666),
        (21.0247, d17, None),
        (21.7948, 3.4, 1.744),
        (-29.6145, 0.15, None),
        (16.7821, 3.9, 1.57099),  # 20
        (-16.7735, 0.7, 1.80518),
        (16.8017, d22, None),
        (-100.0, 2.0, 1.53368),
        (-14.8007, 2.2, None),
        (INF, 1.0, 1.51633),  # 25
        (INF, 0.3, None),
        (INF, 0.7, 1.51633),
        (INF, 0.5313, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8730587B2/example-3")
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
lens = build(table, epd=epd, angle=38.3)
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
