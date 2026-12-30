"""Miniature camera lens, 7 elements, 6.784 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 2.81494

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.002835, -0.001993, 0.00075, -0.0001947, 0.0, 0.0, 0.0),
    2: (0.0, 0.004028, -0.0003504, -0.0004328, -2.621e-05, 0.0, 0.0, 0.0),
    4: (0.0, -0.01959, 0.004377, -0.00164, 7.274e-05, 0.0, 0.0, 0.0),
    5: (0.0, -0.02873, 0.004153, -0.001392, 4.673e-05, 0.0, 0.0, 0.0),
    6: (0.0, -0.001476, -0.001217, -0.0001763, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -0.000428, -0.002006, -0.0002511, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -0.0207, 5.45e-05, -0.0004224, 5.841e-05, 0.0, 0.0, 0.0),
    9: (0.0, -0.01648, 0.001379, -0.0001328, 1.979e-05, 0.0, 0.0, 0.0),
    10: (0.0, 0.001209, 0.001954, -3.294e-05, -4.819e-06, 0.0, 0.0, 0.0),
    11: (-2.602, -0.01182, 0.00176, 0.0001226, -1.221e-05, -8.281e-07, 5.965e-08, 0.0),
    12: (0.0, 0.002749, -0.0007283, 3.11e-05, -1.901e-06, 6.359e-08, 0.0, 0.0),
    13: (0.0, -0.003373, -0.0001473, 5.12e-06, -2.92e-07, 2.409e-08, -5.741e-10, 0.0),
    14: (0.0, -0.01657, 0.0006112, 8.132e-06, -9.332e-07, 1.231e-08, 2.203e-10, -4.533e-12),
    15: (-4.83, -0.008723, 0.0005285, -2.169e-05, 5.06e-07, -6.843e-09, 5.44e-11, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.551, 0.656, 1.5438),  # 1
    (-19.094, -0.009, None),
    (INF, 0.05, None),
    (3.42, 0.465, 1.6142),
    (2.777, 0.592, None),  # 5
    (-61.014, 1.211, 1.5346),
    (-3.5, 0.052, None),
    (-7.043, 0.867, 1.6142),
    (20.788, 0.503, None),
    (-3.693, 1.224, 1.5346),  # 10
    (-1.929, 0.053, None),
    (16.832, 0.829, 1.6142),
    (7.928, 0.537, None),
    (6.4006, 1.0, 1.5346),
    (2.3387, 0.8, None),  # 15
    (INF, 0.3, 1.564),
    (INF, 0.773, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10495855B2/example-6")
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
lens = build(ROWS, angle=41.1)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
