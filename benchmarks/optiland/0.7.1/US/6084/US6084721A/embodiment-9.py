"""Zoom lens, 24 elements, 9 to 378.14 mm, f/1.75 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 26
EPD = 0.45  # no value depends on it

POSITIONS = {  # d8, d15, d18, d25, d44
    1: (2.86, 0.54, 177.08, 3.3, 10.451483),
    2: (60.36, 20.71, 94.99, 7.72, 10.450108),
    3: (98.36, 18.16, 51.93, 15.33, 10.448457),
    4: (120.16, 1.96, 25.89, 35.76, 10.455353),
    5: (127.8, 0.26, 0.36, 55.36, 10.429123),
}

ASPHERES = {  # surface: K, A6, A8
    16: (0.0, 5.39339e-09, -4.42113e-12),
    18: (0.0, 4.83785e-09, -2.15482e-12),
}  # fmt: skip


def rows(d8, d15, d18, d25, d44):
    """Surfaces 1 to 44: radius, thickness, index."""
    return [
        (213.82, 5.5, 1.76168),  # 1
        (140.472, 0.8, None),
        (140.638, 23.35, 1.43496),
        (11368.276, 0.3, None),
        (236.872, 11.14, 1.43496),  # 5
        (1256.331, 0.3, None),
        (143.791, 13.65, 1.49845),
        (577.391, d8, None),
        (246.14, 2.0, 1.82017),
        (37.382, 7.76, None),  # 10
        (-82.661, 1.8, 1.77621),
        (67.535, 5.13, None),
        (-79.425, 1.8, 1.77621),
        (43.67, 6.75, 1.93306),
        (-2838.08, d15, None),  # 15
        (73.257, 1.8, 1.77621),
        (35.412, 7.42, 1.51825),
        (-292.764, d18, None),
        (151.538, 8.64, 1.49845),
        (-94.399, 0.3, None),  # 20
        (82.511, 2.5, 1.85501),
        (48.012, 11.51, 1.49845),
        (-198.507, 0.3, None),
        (65.711, 7.86, 1.48915),
        (656.575, d25, None),  # 25
        (INF, 2.26, None),
        (-117.343, 1.8, 1.79013),
        (29.16, 4.13, 1.81265),
        (84.628, 6.85, None),
        (-23.828, 1.6, 1.73234),  # 30
        (48.328, 9.35, 1.59911),
        (-25.043, 33.98, None),
        (-83.322, 5.19, 1.48915),
        (-31.208, 0.2, None),
        (-55.29, 2.2, 1.79013),  # 35
        (42.258, 7.02, 1.50349),
        (-61.206, 1.1, None),
        (113.866, 7.49, 1.55099),
        (-27.59, 2.2, 1.81265),
        (-80.256, 0.2, None),  # 40
        (57.43, 5.72, 1.51977),
        (-78.256, 5.0, None),
        (INF, 50.0, 1.51825),
        (INF, d44, None),  # 44
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6084721A/embodiment-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
