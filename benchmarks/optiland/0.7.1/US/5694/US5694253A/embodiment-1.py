"""Zoom lens, 16 elements, 28.8 to 194 mm, f/3.63 to 5.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d30
    1: (1.7, 18.15, 7.76, 38.720241),
    2: (17.77, 9.73, 3.49, 63.242317),
    3: (37.68, 1.8, 1.06, 79.19191),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.0079e-05, 1.2863e-08, -1.1779e-10, 7.2601e-13),
    22: (0.0, -2.3691e-05, 7.3476e-10, -1.8113e-11, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (180.4099, 1.8, 1.79504),  # 1
        (52.6893, 9.9, 1.603),
        (-605.399, 0.1, None),
        (51.2562, 5.7, 1.7481),
        (225.6528, d5, None),  # 5
        (-449.3097, 1.5, 1.84042),
        (17.4865, 3.9, None),
        (-61.4256, 1.2, 1.79668),
        (81.9064, 0.1, None),
        (30.3406, 4.7, 1.74077),  # 10
        (-30.3406, 0.7, None),
        (-20.6289, 1.2, 1.79668),
        (32.4753, 2.4, 1.86074),
        (164.1643, d14, None),
        (INF, 0.7, None),  # 15
        (37.5993, 3.5, 1.62374),
        (-80.255, 0.1, None),
        (25.8535, 3.7, 1.5168),
        (-364.9115, 1.0, None),
        (-47.3393, 1.2, 1.80458),  # 20
        (92.9472, d21, None),
        (24.2174, 5.0, 1.48749),
        (-40.0707, 1.6, None),
        (45.4318, 1.5, 1.80384),
        (19.2324, 2.0, None),  # 25
        (76.4914, 2.7, 1.58144),
        (-62.9262, 0.1, None),
        (51.7632, 5.9, 1.57501),
        (-17.0, 1.2, 1.79668),
        (68.8222, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5694253A/embodiment-1")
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
