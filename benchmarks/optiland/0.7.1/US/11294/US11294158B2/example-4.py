"""US11294158B2/example-4: zoom lens, 26 elements, 80.026 to 241.679 mm, f/2.75 to 3.31. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d15, d23, d28, d34
    1: (80.026, 2.75, 16.3, 1.55, 31.743, 25.144, 13.94),
    2: (241.679, 3.31, 5.3, 61.664, 1.399, 5.344, 3.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 5.5208061e-08, -1.0072006e-12, 1.8425175e-15, -3.4323967e-19, -2.2370932e-23),
    14: (0.0, -9.4799847e-08, 1.3863543e-12, -1.1762874e-14, 4.6800143e-18, -9.5196151e-22),
}  # fmt: skip


def rows(d15, d23, d28, d34):
    """Surfaces 1 to 47: radius, thickness, (index, Abbe number)."""
    return [
        (649.99488, 2.9, (1.48749, 70.24)),  # 1
        (93.22164, 1.101, None),
        (90.29764, 8.359, (1.84666, 23.88)),
        (218.54936, 6.549, None),
        (-350.14459, 2.5, (1.90265, 35.77)),  # 5
        (173.74632, 3.299, None),
        (191.08646, 10.493, (1.53775, 74.7)),
        (-183.48858, 0.12, None),
        (145.56773, 2.46, (1.80518, 25.46)),
        (110.93434, 21.737, None),  # 10
        (109.30382, 2.5, (1.84666, 23.8)),
        (76.69036, 13.116, (1.437, 95.1)),
        (-1270.71582, 0.12, None),
        (79.71062, 9.784, (1.53775, 74.7)),
        (519.34539, d15, None),  # 15
        (77.67278, 7.65, (1.7495, 35.33)),
        (-93.00427, 0.91, (1.497, 81.54)),
        (64.20065, 4.041, None),
        (-1624.45869, 0.81, (1.72916, 54.68)),
        (37.87836, 3.239, (1.75211, 25.05)),  # 20
        (58.71926, 6.636, None),
        (-50.05408, 1.0, (1.816, 46.62)),
        (179.37103, d23, None),
        (273.09662, 3.787, (1.8485, 43.79)),
        (-126.10415, 0.12, None),  # 25
        (420.89807, 4.481, (1.53775, 74.7)),
        (-83.74654, 1.31, (1.84661, 23.88)),
        (-263.60224, d28, None),
        (INF, 1.314, None),  # 29: stop
        (135.56229, 3.431, (1.59282, 68.62)),  # 30
        (-383.52658, 0.12, None),
        (61.16572, 9.188, (1.53775, 74.7)),
        (-57.65053, 0.8, (1.90043, 37.37)),
        (124.22061, d34, None),
        (59.9314, 1.2, (1.59349, 67)),  # 35
        (47.1985, 8.015, (1.5927, 35.31)),
        (-124.50526, 1.997, None),
        (48.17573, 6.274, (1.53775, 74.7)),
        (-439.4158, 0.7, (1.8707, 40.73)),
        (37.26081, 4.154, None),  # 40
        (683.19786, 4.179, (1.5186, 69.89)),
        (-64.94934, 22.526, None),
        (-34.57507, 0.81, (1.55032, 75.5)),
        (192.15057, 3.324, (1.84661, 23.88)),
        (-120.2917, 2.0, None),  # 45
        (INF, 2.62, (1.5168, 64.2)),
        (INF, 40.105, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11294158B2/example-4")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
