"""Zoom lens, 20 elements, 28.8086 to 101.8857 mm, f/2.9114 to 2.9097. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, from F/10, not given, object distance, d5, d12, d27, d30, d35
    1: (2.8809, INF, 1.0, 30.498, 1.4949, 8.2462, 13.5),
    2: (4.9984, INF, 19.8699, 12.5471, 5.7522, 8.6536, 15.4589),
    3: (10.1889, INF, 48.7357, 1.3, 7.6084, 12.008, 19.6524),
    4: (2.81192, 640.0, 1.0, 30.498, 1.9137, 7.8274, 13.5),
    5: (4.67883, 632.4574, 19.8699, 12.5471, 6.8779, 7.5279, 15.4589),
    6: (8.24739, 605.4345, 48.7357, 1.3, 11.1287, 8.4877, 19.6524),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, -3.71224e-06, -7.54248e-10, -8.10446e-12, 1.58508e-14, 0.0),
    22: (8.7544, -3.73634e-06, -9.94629e-08, 2.10401e-10, 2.38821e-13, 5.85973e-16),
    23: (0.0, 2.23671e-05, -1.20692e-07, 7.69895e-11, 5.84925e-13, 0.0),
    26: (0.0, 2.26546e-05, -9.9862e-08, 2.72553e-10, -2.12889e-12, 5.61288e-15),
    27: (0.0, 1.70547e-05, -3.8496e-08, 3.62167e-10, -2.64544e-12, 6.4848e-15),
    34: (0.0, 2.24163e-06, 9.38154e-08, -2.94316e-10, 1.98794e-13, 0.0),
    35: (0.0, -1.23427e-05, 6.39381e-08, -2.28462e-10, 1.2736e-13, 0.0),
}  # fmt: skip


def rows(d5, d12, d27, d30, d35):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (297.5731, 1.5, 1.92119),  # 1
        (137.758, 7.9005, 1.59282),
        (-281.1578, 0.2, None),
        (67.1396, 5.5565, 1.59282),
        (137.62, d5, None),  # 5
        (132.8796, 1.2, 1.883),
        (23.3857, 7.6843, None),
        (-81.8769, 1.2, 1.755),
        (25.0947, 12.3276, 1.7888),
        (-45.9757, 3.0568, None),  # 10
        (-29.1025, 1.2, 1.85135),
        (-73.062, d12, None),
        (INF, 1.2, None),
        (63.4705, 2.8962, 1.92286),
        (200.0, 0.2, None),  # 15
        (28.0309, 7.3539, 1.618),
        (170.0544, 0.3589, None),
        (43.3025, 1.2, 1.85478),
        (19.4226, 8.6987, 1.59282),
        (-68.0, 1.2, 1.90366),  # 20
        (40.448, 3.5558, None),
        (-79.5113, 1.2, 1.88202),
        (-244.9386, 0.2, None),
        (29.611, 7.1754, 1.618),
        (-50.0966, 0.2, None),  # 25
        (1444.6811, 2.5223, 1.88202),
        (-78.0022, d27, None),
        (222.419, 3.0223, 1.92119),
        (-48.0792, 0.9, 1.788),
        (22.7893, d30, None),  # 30
        (51.41, 1.5, 1.90366),
        (21.4867, 8.6463, 1.60562),
        (-50.6655, 6.4054, None),
        (-24.4947, 1.5, 1.6935),
        (-62.5408, d35, None),  # 35
        (INF, 2.5, 1.5168),
        (INF, 1.0, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12158567B2/table-21")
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
lens = build(table, epd=epd, angle=38.422)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=22.4917)
out["ih_2"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=11.4289)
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
