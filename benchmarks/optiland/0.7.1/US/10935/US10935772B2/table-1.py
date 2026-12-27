"""US10935772B2/table-1: zoom lens, 20 elements, 24.695 to 101.989 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d13, d29, d32
    1: (24.695, 4.119, 42.156, 1.0, 38.86, 1.242, 7.117),
    2: (59.995, 4.12, None, 27.253, 10.474, 8.791, 18.194),
    3: (101.989, 4.119, None, 51.899, 1.3, 13.609, 19.019),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.8735e-06, 2.9593e-09, -1.3867e-11, 1.5854e-14, -8.4316e-18),
    12: (0.0, 3.0985e-05, -3.0498e-07, 2.1696e-09, -7.7151e-12, 1.1327e-14),
    13: (0.0, 1.7444e-05, -3.0958e-07, 2.0521e-09, -7.3574e-12, 1.0024e-14),
    16: (0.0, 1.2534e-05, -6.6064e-09, 8.6021e-11, -4.2944e-13, 9.2479e-16),
    20: (0.0, 2.1197e-06, -8.9016e-09, 6.0935e-11, -2.0221e-13, 2.6903e-16),
    32: (0.0, 1.9583e-06, 1.0589e-08, -4.3641e-10, 3.7956e-12, -1.363e-14),
}  # fmt: skip


def rows(d5, d13, d29, d32):
    """Surfaces 1 to 38: radius, thickness, (index, Abbe number)."""
    return [
        (164.8841, 1.3, (2.00069, 25.46)),  # 1
        (106.9087, 5.753, (1.59282, 68.62)),
        (2049.3432, 0.2, None),
        (64.4678, 5.097, (1.59282, 68.62)),
        (127.737, d5, None),  # 5
        (66.2535, 1.4, (1.87483, 41.12)),
        (16.5245, 8.916, None),
        (-116.2454, 0.8, (1.8568, 41.86)),
        (56.4149, 0.2, None),
        (61.8227, 9.135, (1.73319, 26.22)),  # 10
        (-25.7135, 0.3, None),
        (-22.4217, 1.2, (1.70845, 51.27)),
        (-103.8458, d13, None),
        (INF, 1.2, None),  # 14: stop
        (44.2087, 3.473, (1.6935, 53.18)),  # 15
        (-219.2615, 1.536, None),
        (-866.8618, 0.8, (1.84984, 37.32)),
        (94.5183, 4.469, (1.59282, 68.62)),
        (-44.7943, 0.3, None),
        (-82.7341, 0.9, (1.74007, 48.57)),  # 20
        (56.0779, 2.635, (1.84666, 23.78)),
        (183.1346, 2.578, None),
        (41.0183, 5.387, (1.74192, 48.43)),
        (-63.8393, 0.2, None),
        (-539.6209, 0.8, (1.9711, 29.19)),  # 25
        (20.6597, 6.228, (1.497, 81.61)),
        (-111.4492, 0.238, None),
        (51.0216, 5.332, (1.618, 63.39)),
        (-79.8317, d29, None),
        (-139.9604, 2.5, (1.80809, 22.76)),  # 30
        (-31.156, 0.9, (1.6935, 53.18)),
        (23.4283, d32, None),
        (246.3353, 7.306, (1.59282, 68.62)),
        (-27.2244, 0.2, None),
        (-31.7701, 0.8, (1.80897, 38.14)),  # 35
        (-80.5852, 36.7, None),
        (INF, 2.0, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10935772B2/table-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
