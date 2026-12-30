"""Zoom lens, 16 elements, 14.3 to 271.979 mm, f/1.93 to 5.242. Optiland 0.7.1.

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
    1: (1.4302, INF, 1.18, 48.117, 12.441, 7.376, 3.977, 13.467),
    2: (5.08151, INF, 25.106, 24.191, 2.2, 12.448, 11.596, 11.017),
    3: (27.2064, INF, 47.097, 2.2, 1.7, 2.562, 28.891, 4.108),
    4: (1.39646, 100.0, 1.18, 48.117, 12.441, 7.94, 3.413, 13.467),
    5: (5.03889, 3000.0, 25.106, 24.191, 2.2, 12.733, 11.311, 11.017),
    6: (27.8707, 5000.0, 47.097, 2.2, 1.7, 5.18, 26.273, 4.108),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 8.7075e-06, -1.2667e-08, -2.8952e-12, 1.1447e-13, -1.9398e-16),
    16: (-0.3996, -3.1482e-06, -8.3795e-09, 1.3332e-10, -5.2342e-13, 0.0),
    17: (0.0, 1.115e-06, 4.7637e-09, 6.0913e-11, -3.7826e-13, 0.0),
    20: (0.0, -6.1635e-06, 2.8278e-08, -1.6017e-10, 4.3006e-13, 0.0),
    21: (0.0, 1.4344e-05, 1.7265e-08, -8.2414e-11, 2.8455e-13, 0.0),
    28: (0.0, 1.1352e-07, -5.9156e-08, 6.605e-10, -2.5777e-12, 0.0),
    29: (0.0, 2.7793e-05, -1.5594e-07, 1.3697e-09, -5.4149e-12, 0.0),
}  # fmt: skip


def rows(d7, d14, d19, d24, d27, d29):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (149.746, 1.5, 2.0033),  # 1
        (67.933, 10.04, 1.497),
        (-977.568, 0.15, None),
        (71.015, 5.3, 1.497),
        (235.734, 0.15, None),  # 5
        (59.516, 5.57, 1.7292),
        (215.26, d7, None),
        (1294.217, 0.2, 1.5141),
        (240.0, 1.4, 1.8348),
        (20.678, 7.42, None),  # 10
        (-30.52, 0.9, 1.8042),
        (30.52, 0.665, None),
        (34.711, 3.6, 1.9591),
        (-345.629, d14, None),
        (INF, 0.6, None),  # 15
        (22.745, 5.907, 1.5533),
        (500.0, 0.2, None),
        (57.677, 0.9, 1.883),
        (26.043, d19, None),
        (21.722, 7.0, 1.535),  # 20
        (-189.681, 1.322, None),
        (36.096, 0.9, 1.9108),
        (15.6, 8.384, 1.5503),
        (-40.154, d24, None),
        (-3961.364, 4.568, 1.8052),  # 25
        (-16.744, 0.9, 1.9108),
        (20.722, d27, None),
        (122.925, 4.636, 1.5891),
        (-27.889, d29, None),
        (INF, 1.2, 1.5163),  # 30
        (INF, 1.0, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11487092B2/table-4")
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
lens = build(table, epd=epd, angle=37.674)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=11.002)
out["ih_2"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=2.16)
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
