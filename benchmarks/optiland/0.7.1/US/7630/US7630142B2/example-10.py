"""Zoom lens, 13 elements, 5.45 to 52.65 mm, f/3.45 to 4.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.27  # no value depends on it

POSITIONS = {  # d5, d10, d14, d19, d22, d24
    1: (0.51, 14.78, 8.04, 1.38, 3.93, 8.25),
    2: (9.94, 5.07, 1.0, 4.23, 4.95, 11.41),
    3: (16.76, 1.03, 0.94, 8.75, 9.98, 1.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -1.16015e-05, -4.58545e-08, -3.84761e-10, -3.35581e-12),
    5: (0.0, 1.33373e-05, -4.99311e-08, -5.87507e-10, 1.02292e-12),
    7: (0.0, -0.000520765, -2.71776e-06, -1.24289e-07, -1.36863e-08),
    15: (-0.134, -0.000102927, 1.88604e-06, -3.12601e-08, -5.20707e-10),
    16: (0.0, 0.000218544, 4.30526e-06, -1.07154e-07, 6.4745e-10),
    23: (0.0, -0.000432618, 2.3811e-05, -1.34005e-06, 2.83017e-08),
    24: (0.0, -0.000289557, 1.99791e-05, -1.10217e-06, 2.2482e-08),
}  # fmt: skip


def rows(d5, d10, d14, d19, d22, d24):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (653.204, 1.22, 1.84666),  # 1
        (45.09, 2.75, 1.48749),
        (-1318.53, 0.15, None),
        (17.489, 3.89, 1.58913),
        (-89.343, d5, None),  # 5
        (-69.566, 0.85, 1.7432),
        (5.831, 3.24, None),
        (-17.167, 0.65, 1.72916),
        (36.171, 1.67, 1.92286),
        (-70.564, d10, None),  # 10
        (INF, 0.99, None),
        (270.431, 1.22, 1.8061),
        (-40.685, 10.3, None),
        (INF, d14, None),
        (10.699, 5.2, 1.497),  # 15
        (-9.876, 0.3, None),
        (-17.644, 0.75, 1.883),
        (43.893, 1.92, 1.6727),
        (-34.846, d19, None),
        (24.139, 3.18, 1.497),  # 20
        (-14.346, 0.7, 1.90366),
        (20.703, d22, None),
        (78.738, 2.44, 1.58313),
        (-13.952, d24, None),
        (INF, 0.85, 1.54771),  # 25
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.6, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7630142B2/example-10")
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
