"""Zoom projector lens 97 to 187 mm, F/6.6, with plastic aspheres, for a flat display. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15
    1: (106.6248, 0.1786),
    2: (7.8222, 98.9813),
    3: (43.2807, 40.3244),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 5.7724e-07, 7.3907e-11, 5.2397e-14, -2.2704e-17, 1.0569e-21, 3.2716e-24),
    4: (-1.0, -4.4325e-07, -2.7693e-10, 2.583e-13, -9.2185e-17, -4.4867e-20, 1.7037e-23),
    8: (0.0, -3.84e-07, -4.1832e-11, -3.9682e-14, -4.3311e-17, -1.2823e-20, 2.5134e-23),
    14: (0.0, -2.919e-07, -3.9975e-11, -1.2051e-14, -5.6163e-18, 5.8932e-21, -3.3636e-24),
}  # fmt: skip


def rows(d7, d15):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.69681, None),  # 1
        (100.0, 8.3, 1.49354),
        (42.8438, 28.57154, None),
        (-110.0461, 5.0, 1.49354),
        (629.1417, 0.53389, None),  # 5
        (82.9746, 11.09166, 1.79179),
        (154.6644, d7, None),
        (143.5025, 21.5, 1.49354),
        (1314.553, 28.69805, None),
        (-83.7371, 8.6, 1.7231),  # 10
        (277.7317, 0.3, None),
        (142.3509, 22.30458, 1.49354),
        (-65.7208, 0.3, None),
        (722.7241, 9.5, 1.49354),
        (-149.5103, d15, None),  # 15
        (INF, 5.0, 1.52458),
        (INF, -100.0, None),
        (INF, 324.991, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5313330A/example-2")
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
