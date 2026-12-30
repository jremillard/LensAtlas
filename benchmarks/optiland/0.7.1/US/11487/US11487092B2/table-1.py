"""Zoom lens, 16 elements, 14.3 to 271.989 mm, f/1.936 to 5.23. Optiland 0.7.1.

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
    1: (1.43011, INF, 1.18, 48.117, 14.894, 7.6, 3.246, 13.07),
    2: (5.08371, INF, 25.106, 24.191, 2.466, 12.858, 11.675, 11.812),
    3: (27.2058, INF, 47.097, 2.2, 1.7, 1.628, 31.582, 3.9),
    4: (1.38688, 100.0, 1.18, 48.117, 14.894, 8.465, 2.381, 13.07),
    5: (5.03639, 3000.0, 25.106, 24.191, 2.466, 13.223, 11.31, 11.812),
    6: (27.5452, 5000.0, 47.097, 2.2, 1.7, 4.814, 28.397, 3.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 8.7075e-06, -1.2667e-08, -2.8952e-12, 1.1447e-13, -1.9398e-16),
    16: (-0.3962, -3.1935e-06, -3.2391e-09, 9.1428e-11, -4.0392e-13, 0.0),
    17: (0.0, 2.6763e-06, 1.4293e-08, -7.176e-12, -2.4307e-13, 0.0),
    20: (0.0, -7.3335e-06, 2.9615e-08, -1.7904e-10, 4.5458e-13, 0.0),
    21: (0.0, 7.5216e-06, 2.0155e-08, -1.3974e-10, 4.3368e-13, 0.0),
    28: (0.0, -1.1916e-05, 5.851e-08, 3.8618e-10, -3.3096e-12, 0.0),
    29: (0.0, 9.8457e-06, -5.2274e-08, 1.5074e-09, -7.5729e-12, 0.0),
}  # fmt: skip


def rows(d7, d14, d19, d24, d27, d29):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (120.88, 1.5, 2.0033),  # 1
        (62.8, 10.04, 1.497),
        (5420.0, 0.15, None),
        (69.9, 5.3, 1.497),
        (205.5, 0.15, None),  # 5
        (62.6, 5.57, 1.7292),
        (250.0, d7, None),
        (1294.217, 0.2, 1.5141),
        (240.0, 1.4, 1.8348),
        (19.92, 7.42, None),  # 10
        (-30.55, 0.9, 1.8042),
        (30.55, 0.665, None),
        (34.4, 3.6, 1.9591),
        (-439.0, d14, None),
        (INF, 0.6, None),  # 15
        (22.939, 6.0, 1.6188),
        (500.0, 0.2, None),
        (46.661, 0.9, 1.9108),
        (25.414, d19, None),
        (22.269, 6.717, 1.535),  # 20
        (-139.63, 0.2, None),
        (39.095, 0.9, 1.9108),
        (15.643, 7.406, 1.497),
        (-48.595, d24, None),
        (169.055, 5.6, 1.8052),  # 25
        (-18.659, 0.9, 1.9108),
        (21.831, d27, None),
        (60.369, 4.344, 1.5891),
        (-42.512, d29, None),
        (INF, 1.2, 1.5163),  # 30
        (INF, 1.0, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11487092B2/table-1")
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
lens = build(table, epd=epd, angle=37.409)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=10.993)
out["ih_2"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=2.132)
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
