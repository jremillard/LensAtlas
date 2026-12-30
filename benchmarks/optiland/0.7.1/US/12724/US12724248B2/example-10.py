"""Zoom lens, 20 elements, 72.1 to 194.01 mm, f/2.91 to 2.92. Optiland 0.7.1.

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
    1: (24.7766, 2.0, 18.2253, 37.6931, 23.4301, 8.8226, 10.8374, 6.0634, 1.001646),
    2: (40.8374, 36.7199, 12.8027, 15.7093, 16.1162, 7.6585, 10.6564, 7.4088, 1.000982),
    3: (66.4418, 69.0419, 7.3188, 1.0012, 3.9829, 3.0, 19.3271, 3.3991, 0.9992),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    14: (0.0, -1.66065e-06, -1.03894e-09, -1.37293e-12, 1.54808e-16, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (0.0, -2.25769e-06, 2.6337e-08, -5.10494e-10, 6.34501e-12, -5.0102e-14, 2.47738e-16, -7.39129e-19, 1.21174e-21, -8.3454e-25),
    25: (5.92, -6.36733e-06, 7.66082e-09, -5.39754e-11, 1.40567e-13, -1.65794e-16, 0.0, 0.0, 0.0, 0.0),
    26: (-0.03905, 7.31884e-07, 4.21926e-09, -3.39511e-11, 9.08068e-14, -1.07352e-16, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d7, d10, d12, d26, d30, d32, d38):
    """Surfaces 1 to 38: radius, thickness, index."""
    return [
        (181.2942, 2.0, 1.7859),  # 1
        (94.9105, 8.0831, 1.437),
        (-1233.3435, 0.1856, None),
        (86.4633, 8.2236, 1.437),
        (-3047.0924, d5, None),  # 5
        (170.8177, 1.5, 1.55032),
        (44.3517, d7, None),
        (-85.2992, 1.1, 1.59282),
        (77.0039, 2.2762, 1.85451),
        (189.2261, d10, None),  # 10
        (51.3426, 2.6924, 1.8707),
        (93.6733, d12, None),
        (INF, 1.216, None),
        (52.8112, 3.726, 1.8061),
        (134.4106, 0.5399, None),  # 15
        (63.6669, 1.05, 1.8061),
        (27.1092, 7.2701, 1.437),
        (967.1595, 2.7806, None),
        (-87.5299, 2.3283, 1.80809),
        (-48.9605, 1.69, 1.6935),  # 20
        (73.0784, 1.2154, None),
        (47.1479, 8.1226, 1.437),
        (-39.3162, 1.05, 1.85451),
        (-540.976, 0.9596, None),
        (71.0632, 6.6314, 1.7645),  # 25
        (-50.1676, d26, None),
        (-605.2833, 1.9653, 1.86966),
        (-103.6006, 0.15, None),
        (462.1732, 0.8, 1.755),
        (32.085, d30, None),  # 30
        (54.0735, 5.812, 1.651),
        (-91.0799, d32, None),
        (-572.5013, 1.0, 1.437),
        (50.3131, 6.6368, None),
        (-34.8919, 1.0, 1.497),  # 35
        (-213.8124, 29.4117, None),
        (INF, 2.5, 1.5168),
        (INF, d38, None),  # 38
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12724248B2/example-10")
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
lens = build(table, epd=epd, angle=16.44)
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
