"""Zoom lens, 14 elements, 22.6 to 78 mm, f/4.1 to 5.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d21, d26
    1: (1.845, 9.859, 5.3, 31.697605),
    2: (12.466, 4.319, 1.467, 46.456392),
    3: (19.246, 2.0, 1.0, 49.719469),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (0.0, 3.3e-05, 0.0, 0.0, 0.0, 0.0),
    17: (0.0, 3.3e-05, 0.0, 0.0, 0.0, 0.0),
    24: (0.0, -0.00010469, -3.4301e-07, -5.3437e-10, -1.4584e-11, -7.5981e-16),
}  # fmt: skip


def rows(d5, d13, d21, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (122.692, 1.3, 1.8335),  # 1
        (51.521, 6.55, 1.58913),
        (-185.231, 0.1, None),
        (27.634, 4.25, 1.713),
        (57.348, d5, None),  # 5
        (51.452, 1.1, 1.8042),
        (10.185, 4.4, None),
        (-30.276, 0.95, 1.7545),
        (20.585, 0.3, None),
        (16.78, 3.7, 1.75),  # 10
        (-38.497, 0.94, None),
        (-14.318, 1.3, 1.6968),
        (-47.972, d13, None),
        (INF, 0.5, None),
        (32.322, 1.5, 1.62041),  # 15
        (-24.847, 0.5, None),
        (-24.847, 1.31, 1.62041),
        (-24.706, 0.11, None),
        (24.077, 4.71, 1.51742),
        (-12.877, 1.36, 1.80741),  # 20
        (133.539, d21, None),
        (35.194, 4.82, 1.51823),
        (-17.079, 1.47, None),
        (-125.833, 0.1, 1.5179),
        (-56.309, 1.4, 1.805),  # 25
        (39.727, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6266189B1/embodiment-7")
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
