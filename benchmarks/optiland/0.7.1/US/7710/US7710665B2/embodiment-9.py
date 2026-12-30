"""Miniature camera lens, 5 elements, 5.701 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.038576, -0.0025813393, -0.00074665209, 1.7674786e-06, -8.0524103e-05, 0.0, 0.0),
    2: (0.72967817, 0.00062734922, -0.00021421181, 3.1819697e-05, -5.004282e-05, 0.0, 0.0),
    6: (-7.0984056, -0.0030631358, -0.002536169, 0.0019529769, 0.00050037594, -0.00013588134, 0.0),
    7: (-4.5495943, -0.0651016, 0.02501146, -0.0056553461, 0.00074189665, 2.6380166e-05, 0.0),
    8: (-278.18367, -0.038866075, 0.0019110807, 0.0045837171, -0.0018574757, 0.00029333257, -1.618965e-05),
    9: (-7.8674957, -0.027643684, 0.0053197145, -0.00072554463, 4.7713893e-05, -1.3241152e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.592, 1.4, 1.583),  # 1
    (-6.984, 0.06, None),
    (49.772, 1.07, 1.694),
    (-2.547, 0.4, 1.613),
    (4.056, 0.52, None),  # 5
    (-6.89, 1.5, 1.53),
    (-1.277, 0.1, None),
    (-6.68, 1.04, 1.53),
    (1.85, 1.0, None),
    (INF, 0.145, 1.5168),  # 10
    (INF, 0.71, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7710665B2/embodiment-9")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
