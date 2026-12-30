"""Miniature camera lens, 5 elements, 3.821 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.383532  # from F/10, not given

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.038401, -0.010756, 0.083927, -0.3394, 0.73877, -0.99462, 0.74666, -0.26875),
    3: (-69.831, -0.014014, -0.26541, 1.1848, -2.9104, 4.1601, -3.2327, 1.0053),
    4: (94.605, -0.074178, 0.14182, 0.033335, -0.11134, 0.12533, -0.016778, -0.068937),
    5: (31.373, -0.10066, 1.0523, -5.8677, 20.972, -42.93, 46.708, -21.079),
    6: (93.025, -0.23563, 0.47262, -3.1392, 11.869, -25.469, 29.307, -14.118),
    7: (60.121, -0.17643, -0.012135, 0.31873, -0.78934, 1.0431, -0.63723, 0.1441),
    8: (6.6037, -0.082427, 0.084996, -0.13747, 0.13259, -0.06079, 0.013137, -0.0010879),
    9: (-1.1202, 0.22465, -0.22611, 0.18546, -0.09256, 0.027348, -0.0044567, 0.00030592),
    10: (-15.434, -0.084893, 0.032502, -0.0050685, 0.00072159, -0.00014686, 1.9136e-05, -9.1703e-07),
    11: (-13.134, -0.08229, 0.036582, -0.014835, 0.0038035, -0.00060119, 5.3741e-05, -1.9841e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.316, 0.354, 1.5441),  # 1
    (INF, 0.259, 1.5441),  # 2: stop
    (5.669, 0.075, None),
    (22.372, 0.238, 1.6614),
    (5.063, 0.397, None),  # 5
    (-8.248, 0.349, 1.6614),
    (-18.364, 0.432, None),
    (-7.694, 0.604, 1.5441),
    (-1.103, 0.282, None),
    (-2.651, 0.333, 1.5352),  # 10
    (1.643, 0.299, None),
    (INF, 0.21, 1.5168),
    (INF, 0.56, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10739565B2/table-8")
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


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=39.73)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
