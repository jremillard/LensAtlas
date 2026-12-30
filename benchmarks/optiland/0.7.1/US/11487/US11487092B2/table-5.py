"""Zoom lens, 16 elements, 14.305 to 271.986 mm, f/1.931 to 5.249. Optiland 0.7.1.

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
    1: (1.43062, INF, 1.18, 48.117, 14.804, 9.309, 3.049, 12.744),
    2: (5.08355, INF, 25.106, 24.191, 2.2, 14.147, 12.532, 11.026),
    3: (27.2108, INF, 47.097, 2.2, 1.7, 3.444, 30.862, 3.9),
    4: (1.38688, 100.0, 1.18, 48.117, 14.804, 10.107, 2.252, 12.744),
    5: (5.04244, 3000.0, 25.106, 24.191, 2.2, 14.465, 12.214, 11.026),
    6: (27.8796, 5000.0, 47.097, 2.2, 1.7, 6.369, 27.937, 3.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 8.7075e-06, -1.2667e-08, -2.8952e-12, 1.1447e-13, -1.9398e-16),
    16: (-0.4056, -3.2672e-06, -3.9826e-09, 8.0959e-11, -1.727e-13, 0.0),
    17: (0.0, 3.3954e-06, -2.8089e-09, 9.3231e-11, -2.4093e-13, 0.0),
    20: (0.0, 1.1947e-05, 4.1238e-08, -1.4107e-10, 1.0439e-12, 0.0),
    21: (0.0, 3.1087e-05, 5.3956e-08, -1.7813e-10, 1.7589e-12, 0.0),
    28: (0.0, -8.1505e-06, 7.1833e-08, -5.579e-10, 6.7478e-13, 0.0),
    29: (0.0, 1.3068e-05, 3.857e-08, -3.1016e-10, -5.2572e-13, 0.0),
}  # fmt: skip


def rows(d7, d14, d19, d24, d27, d29):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (165.767, 1.5, 2.0033),  # 1
        (70.908, 10.04, 1.497),
        (-568.75, 0.15, None),
        (73.357, 5.3, 1.497),
        (270.963, 0.15, None),  # 5
        (59.328, 5.57, 1.7292),
        (212.983, d7, None),
        (1294.217, 0.2, 1.5141),
        (240.0, 1.4, 1.8348),
        (19.793, 7.42, None),  # 10
        (-30.238, 0.9, 1.8042),
        (30.238, 0.665, None),
        (34.042, 3.6, 1.9591),
        (-343.28, d14, None),
        (INF, 0.6, None),  # 15
        (23.39, 6.0, 1.6188),
        (500.0, 0.2, None),
        (46.84, 0.9, 1.8588),
        (25.706, d19, None),
        (22.627, 6.141, 1.535),  # 20
        (51.517, 0.667, None),
        (31.487, 0.9, 1.9108),
        (15.6, 7.793, 1.5928),
        (-42.058, d24, None),
        (1027.334, 4.078, 1.8052),  # 25
        (-20.051, 0.9, 1.9108),
        (22.127, d27, None),
        (52.267, 4.493, 1.5891),
        (-42.861, d29, None),
        (INF, 1.2, 1.5163),  # 30
        (INF, 1.0, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11487092B2/table-5")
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
lens = build(table, epd=epd, angle=37.416)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=10.997)
out["ih_2"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=2.123)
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
