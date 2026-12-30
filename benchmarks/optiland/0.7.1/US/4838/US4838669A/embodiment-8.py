"""Zoom lens, 7 elements, 35 to 70 mm, f/4.5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (10.776, 6.99884),
    2: (4.563, 22.70211),
    3: (0.421, 43.639472),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-2.8307, -1.0512e-06, 8.7547e-08, 7.6884e-10, -1.2464e-11),
    14: (0.0075, 1.1148e-05, 5.7883e-08, -1.3852e-09, 1.6894e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (18.716, 2.46, 1.69895),  # 1
        (29.382, 2.2, None),
        (-17.806, 1.2, 1.80518),
        (403.814, 1.66, None),
        (-159.395, 3.31, 1.56732),  # 5
        (-30.488, 0.15, None),
        (28.774, 3.34, 1.57099),
        (-19.864, 1.5, None),
        (INF, d9, None),
        (-82.537, 3.9, 1.53172),  # 10
        (-20.168, 0.15, None),
        (-58.177, 1.2, 1.744),
        (93.261, 5.77, None),
        (-11.777, 1.75, 1.72916),
        (-29.056, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4838669A/embodiment-8")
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
