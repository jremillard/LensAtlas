"""Zoom lens, 15 elements, 14.366 to 147.554 mm, f/4.081 to 5.772. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.72  # no value depends on it

POSITIONS = {  # d6, d12, d15, d16, d21, d27
    1: (0.6, 2.825, 12.781, 5.7327, 4.727, 12.902),
    2: (21.147, 3.219, 6.808, 0.7167, 2.287, 33.86),
    3: (43.998, 6.234, 0.794, 0.4757, 1.399, 45.944),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (3235.296, 1.29998e-05, -4.33275e-08, 2.70798e-10, 0.0),
    8: (-0.632, 2.42753e-05, 4.25746e-08, 7.7302e-10, 0.0),
    13: (0.0, 3.12761e-06, 0.0, 0.0, 0.0),
    17: (-0.906, -1.89094e-07, -4.47423e-07, 2.0506e-08, -2.80321e-10),
    18: (-9.232, -1.79345e-06, -4.0242e-07, 2.09141e-08, -2.97477e-10),
    22: (3.173, -2.61272e-05, 3.6949e-07, -9.66544e-10, -1.63856e-11),
    23: (-0.846, 9.50088e-05, 4.79662e-07, 5.02353e-09, 3.53529e-12),
}  # fmt: skip


def rows(d6, d12, d15, d16, d21, d27):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (82.3897, 2.1, 1.8),  # 1
        (44.3575, 0.3, None),
        (44.0796, 7.0885, 1.497),
        (882.6874, 0.15, None),
        (47.7796, 5.0286, 1.618),  # 5
        (224.4121, d6, None),
        (-685.7007, 1.2, 1.8061),
        (14.3941, 5.49, None),
        (-35.6461, 0.9, 1.8061),
        (56.7029, 0.15, None),  # 10
        (28.1342, 3.3187, 1.80518),
        (-30.4471, d12, None),
        (-16.5668, 1.0178, 1.63387),
        (-11.4759, 0.9588, 1.6968),
        (-468.0874, d15, None),  # 15
        (INF, d16, None),
        (21.0015, 2.0097, 1.58913),
        (-132.0931, 0.15, None),
        (30.6052, 4.5398, 1.618),
        (-26.7347, 0.9, 1.90366),  # 20
        (69.6493, d21, None),
        (22.6589, 9.0605, 1.497),
        (-29.0955, 5.38, None),
        (-39.6822, 3.6041, 1.53172),
        (-20.767, 1.2, 1.883),  # 25
        (-93.003, 2.8648, 1.69895),
        (-90.7097, d27, None),
        (INF, 4.0, 1.51633),
        (INF, 0.745, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8432621B2/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
out["ih_2"] = None  # this program cannot calculate it
out["ih_3"] = None  # this program cannot calculate it
print(json.dumps(out))
