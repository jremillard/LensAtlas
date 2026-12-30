"""Zoom lens, 25 elements, 5.82 to 46.58 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 28
EPD = 0.29  # no value depends on it

POSITIONS = {  # d17, d24, d27, d47
    1: (1.35, 37.46, 3.76, 3.527004),
    2: (24.14, 11.57, 6.85, 3.54058),
    3: (36.72, 2.08, 3.76, 3.72002),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 8.735e-07, 8.551e-11, -4.159e-13),
    10: (0.0, 3.079e-07, -1.455e-10, -1.538e-13),
}  # fmt: skip


def rows(d17, d24, d27, d47):
    """Surfaces 1 to 47: radius, thickness, index."""
    return [
        (56.13, 2.5, 1.77621),  # 1
        (35.32, 22.24, None),
        (119.38, 2.0, 1.73234),
        (49.27, 16.55, None),
        (-106.69, 2.0, 1.60548),  # 5
        (174.14, 0.2, None),
        (80.08, 6.2, 1.81265),
        (253.23, 1.7, None),
        (346.14, 12.5, 1.48915),
        (-68.67, 11.4, None),  # 10
        (107.5, 2.0, 1.85501),
        (41.16, 11.0, 1.48915),
        (-1555.49, 0.2, None),
        (75.19, 7.5, 1.50014),
        (-421.18, 0.2, None),  # 15
        (61.85, 7.0, 1.73234),
        (-2207.66, d17, None),
        (61.1, 1.0, 1.88814),
        (18.76, 3.8, None),
        (-63.98, 0.8, 1.80811),  # 20
        (82.33, 3.76, None),
        (-16.14, 0.8, 1.77621),
        (307.48, 3.2, 1.93306),
        (-28.88, d24, None),
        (-26.19, 0.9, 1.77621),  # 25
        (29.28, 3.7, 1.81265),
        (-786.13, d27, None),
        (INF, 2.3, None),
        (-369.12, 3.88, 1.53532),
        (-34.18, 0.15, None),  # 30
        (95.17, 10.11, 1.57392),
        (-22.01, 1.5, 1.88814),
        (-57.56, 14.0, None),
        (63.62, 6.2, 1.50349),
        (-241.89, 0.15, None),  # 35
        (88.5, 6.9, 1.50349),
        (-68.21, 0.15, None),
        (-172.36, 1.75, 1.88814),
        (34.18, 9.4, 1.50229),
        (-52.47, 0.15, None),  # 40
        (-261.12, 1.6, 1.83932),
        (28.1, 8.7, 1.48915),
        (-64.42, 0.15, None),
        (31.76, 5.0, 1.51356),
        (INF, 8.27, None),  # 45
        (INF, 55.5, 1.51825),
        (INF, d47, None),  # 47
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5745300A/example-6")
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
