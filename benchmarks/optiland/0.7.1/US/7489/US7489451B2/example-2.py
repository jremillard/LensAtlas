"""Zoom lens, 16 elements, 6 to 105.04 mm, f/2.88 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d14, d23, d27, d29
    1: (1.0, 25.891, 3.825, 5.879, 0.99476),
    2: (20.17, 6.159, 4.667, 14.027, 1.001818),
    3: (34.48, 1.199, 29.891, 1.027, 1.002113),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (0.0, -0.00010457627, -2.5718709e-06, 8.0606108e-08, -3.1060261e-09, 2.5575354e-11),
    22: (0.0, 1.7458504e-05, 2.770617e-06, 1.1939172e-07, 2.1933088e-10, 3.6122704e-21),
    23: (0.0, 0.00028908983, 4.0707937e-06, 2.223822e-07, 0.0, 0.0),
    24: (0.0, -6.5876933e-05, -2.5524857e-06, 1.1859307e-07, -2.4928421e-09, 0.0),
    27: (0.0, -5.3633713e-05, -2.6306127e-06, 8.8272987e-08, -1.7704644e-09, 0.0),
}  # fmt: skip


def rows(d6, d14, d23, d27, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (49.685, 2.0, 1.84666),  # 1
        (35.011, 0.01, 1.514),
        (35.011, 5.308, 1.497),
        (-388.072, 0.1, None),
        (30.466, 3.32, 1.58913),  # 5
        (56.921, d6, None),
        (42.517, 1.1, 1.7725),
        (7.334, 5.18, None),
        (-23.235, 0.9, 1.62041),
        (21.058, 0.1, None),  # 10
        (15.374, 0.9, 1.497),
        (12.149, 0.01, 1.514),
        (12.149, 2.449, 1.84666),
        (37.074, d14, None),
        (INF, 1.885, None),  # 15
        (8.377, 3.477, 1.58913),
        (25.473, 0.01, 1.514),
        (25.473, 1.099, 1.80518),
        (11.22, 1.345, None),
        (13.08, 2.385, 1.497),  # 20
        (-15.864, 2.0, None),
        (-13.119, 0.9, 1.53048),
        (-61.436, d23, None),
        (20.056, 2.405, 1.53048),
        (-23.047, 0.822, None),  # 25
        (-36.355, 1.2, 1.62017),
        (168.449, d27, None),
        (INF, 3.5, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7489451B2/example-2")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
