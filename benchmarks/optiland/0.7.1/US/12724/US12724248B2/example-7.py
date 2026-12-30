"""Zoom lens, 20 elements, 72.1 to 193.99 mm, f/2.89 to 2.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d7, d10, d12, d26, d30, d32, d38
    1: (24.9481, 2.0, 20.6835, 20.9485, 35.1953, 9.1811, 9.2674, 7.4198, 1.001099),
    2: (40.9653, 36.0413, 11.6711, 9.3714, 21.7428, 7.9196, 10.7125, 7.2374, 1.001003),
    3: (66.2082, 65.842, 7.9435, 1.0765, 3.967, 3.0, 19.8672, 3.0, 1.002093),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    14: (0.0, -1.1023e-06, -9.99562e-10, -5.53302e-13, -9.32887e-16, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (0.0, -1.86856e-06, 1.51885e-08, -3.06851e-10, 4.0196e-12, -3.36058e-14, 1.75562e-16, -5.49616e-19, 9.36114e-22, -6.62538e-25),
    25: (4.60672, -7.38667e-06, 5.16045e-09, -4.30823e-11, 1.16271e-13, -1.13112e-16, 0.0, 0.0, 0.0, 0.0),
    26: (-0.09347, 6.88676e-07, 2.13286e-09, -2.54086e-11, 6.76309e-14, -4.70648e-17, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d7, d10, d12, d26, d30, d32, d38):
    """Surfaces 1 to 38: radius, thickness, index."""
    return [
        (141.2907, 2.0, 1.7859),  # 1
        (78.5442, 8.4435, 1.437),
        (1360.7267, 0.15, None),
        (84.8004, 8.6277, 1.437),
        (-1025.9829, d5, None),  # 5
        (181.1409, 1.5, 1.437),
        (37.9941, d7, None),
        (-78.3743, 1.1, 1.55032),
        (66.4524, 2.3171, 1.85883),
        (138.0369, d10, None),  # 10
        (57.8274, 2.1068, 1.8707),
        (83.669, d12, None),
        (INF, 1.2, None),
        (43.95, 4.7623, 1.8061),
        (200.8178, 2.2132, None),  # 15
        (58.7301, 1.05, 1.8061),
        (23.5181, 7.1853, 1.437),
        (131.9068, 3.4301, None),
        (-87.9056, 2.4227, 1.80809),
        (-45.7293, 1.69, 1.6935),  # 20
        (69.328, 1.0246, None),
        (46.7321, 7.8989, 1.437),
        (-41.9129, 1.05, 1.85451),
        (-415.3089, 0.15, None),
        (62.7044, 6.8733, 1.7645),  # 25
        (-50.434, d26, None),
        (-789.9499, 1.7989, 1.86966),
        (-134.0792, 0.3883, None),
        (471.8729, 0.8, 1.755),
        (33.106, d30, None),  # 30
        (70.2158, 5.8642, 1.651),
        (-68.1983, d32, None),
        (-335.2804, 1.0, 1.437),
        (59.339, 6.32, None),
        (-36.1086, 1.0, 1.497),  # 35
        (-196.0569, 29.4378, None),
        (INF, 2.5, 1.5168),
        (INF, d38, None),  # 38
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12724248B2/example-7")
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
lens = build(table, epd=epd, angle=16.405)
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
