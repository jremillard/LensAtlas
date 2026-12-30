"""Zoom lens, 16 elements, 10.51 to 107.09 mm, f/2.84 to 6.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d21, d26, d36
    1: (3.7007, 1.3, 19.0759, 5.8553, 2.5, 0.490179),
    2: (6.53494, 11.8923, 8.6429, 3.2812, 18.7655, 0.472579),
    3: (12.7042, 26.767, 3.595, 1.8936, 34.554, 0.448965),
    4: (17.527, 31.9657, 1.3, 1.2, 41.2143, 0.436045),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.428, -5.671e-05, -6.4952e-07, 2.4938e-09, -9.9064e-11),
    21: (-0.7695, -0.00011956, -1.1284e-06, 4.0083e-09, -1.2681e-10),
    23: (0.22, 0.00012025, 1.9364e-07, -4.0825e-09, 2.4438e-11),
}  # fmt: skip


def rows(d5, d13, d21, d26, d36):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (58.8582, 1.2, 1.84666),  # 1
        (38.0651, 4.57, 1.497),
        (-959.4532, 0.5, None),
        (51.398, 3.0, 1.6485),
        (269.942, d5, None),  # 5
        (400.0, 1.0, 1.80139),
        (11.8338, 3.44, None),
        (-36.964, 0.85, 1.7725),
        (21.0104, 0.1, None),
        (20.4869, 3.14, 1.8081),  # 10
        (-31.1694, 0.45, None),
        (-22.925, 0.85, 1.755),
        (2252.7127, d13, None),
        (INF, 0.5, None),
        (17.3404, 2.39, 1.618),  # 15
        (-34.1339, 0.1, None),
        (32.0063, 2.45, 1.497),
        (-15.3158, 0.8, 1.883),
        (135.6121, 1.71, None),
        (-9.403, 0.9, 1.80139),  # 20
        (-12.0635, d21, None),
        (26.0597, 2.62, 1.618),
        (-19.0777, 0.5, None),
        (19.3356, 3.04, 1.603),
        (-18.4969, 1.04, 1.7725),  # 25
        (13.1843, d26, None),
        (30.0994, 2.67, 1.497),
        (-263.6185, 1.85, None),
        (-42.055, 0.85, 1.713),
        (-113.6089, 7.83, None),  # 30
        (INF, 1.0, 1.5168),
        (INF, 1.5, None),
        (INF, 1.87, 1.5168),
        (INF, 0.4, None),
        (INF, 0.7, 1.5168),  # 35
        (INF, d36, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7755844B2/embodiment-3")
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
lens = build(table, epd=epd, angle=40.36)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
