"""Zoom lens, 16 elements, 14.311 to 271.972 mm, f/1.932 to 5.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, from F/10, not given, object distance, d7, d14, d19, d24, d27, d29
    1: (1.43119, INF, 1.18, 48.117, 17.971, 11.538, 4.247, 7.782),
    2: (5.07532, INF, 25.106, 24.191, 2.924, 16.445, 13.42, 8.749),
    3: (27.2014, INF, 47.097, 2.2, 1.7, 1.939, 33.999, 3.9),
    4: (1.37113, 100.0, 1.18, 48.117, 17.971, 12.793, 2.993, 7.782),
    5: (5.01674, 3000.0, 25.106, 24.191, 2.924, 16.875, 12.99, 8.749),
    6: (26.5593, 5000.0, 47.097, 2.2, 1.7, 5.642, 30.297, 3.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 8.7075e-06, -1.2667e-08, -2.8952e-12, 1.1447e-13, -1.9398e-16),
    16: (-0.2999, -2.0255e-06, -3.0429e-09, 5.7438e-11, -2.3492e-13, 0.0),
    17: (0.0, 4.7647e-06, 6.4217e-10, 3.7707e-11, -2.1893e-13, 0.0),
    20: (0.0, 1.2776e-07, 4.6327e-08, -1.8737e-10, 7.9e-13, 0.0),
    21: (0.0, 2.0456e-05, 4.9336e-08, -2.9641e-10, 1.001e-12, 0.0),
    28: (0.0, -7.0885e-05, 1.8147e-09, 3.2865e-09, -1.3931e-11, 0.0),
    29: (0.0, -8.0742e-05, -5.1062e-08, 5.159e-09, -2.0415e-11, 0.0),
}  # fmt: skip


def rows(d7, d14, d19, d24, d27, d29):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (322.064, 1.5, 2.0033),  # 1
        (86.821, 9.719, 1.497),
        (-237.177, 0.15, None),
        (97.28, 5.3, 1.497),
        (4894.757, 0.15, None),  # 5
        (55.292, 5.57, 1.7292),
        (188.449, d7, None),
        (1294.217, 0.2, 1.5141),
        (240.0, 1.4, 1.8348),
        (19.512, 7.42, None),  # 10
        (-29.808, 0.9, 1.8042),
        (29.808, 0.665, None),
        (33.287, 3.6, 1.9591),
        (-752.913, d14, None),
        (INF, 0.6, None),  # 15
        (25.844, 6.0, 1.6188),
        (500.0, 0.2, None),
        (53.299, 0.9, 1.5927),
        (33.492, d19, None),
        (21.172, 5.887, 1.535),  # 20
        (215.956, 0.254, None),
        (45.931, 0.9, 1.9108),
        (15.6, 7.46, 1.437),
        (-31.447, d24, None),
        (65.954, 4.0, 1.8052),  # 25
        (-27.85, 0.9, 1.9108),
        (19.502, d27, None),
        (31.384, 4.26, 1.5891),
        (-528.264, d29, None),
        (INF, 1.2, 1.5163),  # 30
        (INF, 1.0, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11487092B2/table-2")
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
epd, distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=36.997)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=11.065)
out["ih_2"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=2.108)
out["ih_3"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["bf_4"] = focus(lens)
epd, distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["bf_5"] = focus(lens)
epd, distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))
