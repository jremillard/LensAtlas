"""Infrared lens, 4 elements, 1.697 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.085  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.60776, -0.1353, 0.5767, -1.4823, -6.724, 32.157, -32.192),
    4: (130.75, 0.11483, -2.5576, 14.563, -44.376, 64.593, -29.79),
    5: (3.3804, -0.17176, -5.3634, 26.733, -71.231, 120.3, -82.568),
    6: (-0.73601, -2.1319, 13.916, -42.475, 70.267, -57.655, 18.41),
    7: (-0.41389, -2.0462, 19.555, -61.526, 102.78, -88.429, 31.389),
    8: (-2.0049, 0.70824, -2.9204, 6.9669, -11.286, 10.296, -3.6368),
    9: (-7.0955, 0.023388, -1.338, 2.1088, -1.4155, 0.45819, -0.05875),
    10: (-3.3474, -0.25029, -0.037454, 0.16118, -0.1012, 0.02514, -0.0020208),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.058, None),  # 1
    (INF, -0.058, None),
    (1.263, 0.428, 1.5275),
    (12.374, 0.329, None),
    (-1.596, 0.523, 1.6157),  # 5
    (-0.681, 0.032, None),
    (-0.696, 0.348, 1.5275),
    (-0.684, 0.03, None),
    (1.037, 0.301, 1.5275),
    (0.501, 0.735, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10288851B2/embodiment-7")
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
