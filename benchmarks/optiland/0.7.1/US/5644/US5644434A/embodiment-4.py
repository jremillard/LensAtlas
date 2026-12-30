"""Zoom lens, 6 elements, 28.7 to 56 mm, f/3.62 to 5.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (17.5, 9.121, 11.524876),
    2: (10.509, 4.785, 23.001613),
    3: (1.719, 3.6, 32.484242),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    7: (0.0, 0.0, 0.00036203, 0.0, 1.5224e-06, 0.0, -1.374e-08, 0.0, -1.0641e-10, 0.0, 0.0),
    8: (0.0, 0.0, 0.00040479, 0.0, 2.4775e-06, 0.0, 1.8262e-08, 0.0, 9.9273e-11, 0.0, 0.0),
    9: (0.0, 5.5964e-05, 4.0187e-05, -2.5207e-06, -1.4776e-07, -2.6686e-08, 3.1615e-08, -2.6931e-09, -2.753e-11, -3.9628e-13, 1.0466e-12),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-618.001, 1.0, 1.6968),  # 1
        (16.252, 1.131, None),
        (17.351, 4.8, 1.807),
        (37.507, d4, None),
        (9.142, 5.021, 1.48749),  # 5
        (-21.772, 0.627, None),
        (-10.701, 3.322, 1.70055),
        (-20.177, d8, None),
        (-30.594, 3.35, 1.5834),
        (-19.086, 3.733, None),  # 10
        (-10.127, 1.0, 1.51602),
        (-40.844, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5644434A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
