"""Miniature camera lens, 5 elements, 4.357 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.5657449, 0.02300173, -0.00167984, 0.0001640051, -8.423025e-05, 0.0, 0.0, 0.0),
    2: (-1.2000086, 0.02733908, 0.002704777, -0.0004111544, -3.900357e-05, 0.0, 0.0, 0.0),
    3: (0.0, -0.005094552, 0.0003344189, 0.0001018824, -0.000730317, 0.0, 0.0, 0.0),
    4: (0.0, -0.0149277, 0.003180139, 0.0002491988, -0.0009277339, 0.0, 0.0, 0.0),
    6: (-0.93999842, -0.04035578, 0.07386463, -0.03297816, -0.01031532, -0.09518441, 0.1619912, -0.07122131),
    7: (-0.4324479, -0.08603765, 0.1470359, -0.1087831, 0.0691849, -0.02528967, -0.002642433, 0.004067004),
    8: (-0.3631481, -0.130053, 0.07240746, -0.0388589, 0.01019404, 0.001306541, -0.00239494, 0.0005971632),
    9: (-0.7277978, -0.02786537, -0.01679106, 0.0155288, -0.004203093, -0.001299921, 0.00087116, -0.0001318162),
    10: (-36.00001, -0.15723, 0.04948221, -0.002319088, -0.001312526, 0.0, 0.0, 0.0),
    11: (-26.31578, -0.07066601, 0.01343866, -0.0007215779, -0.0001628118, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-5.7381, 0.505, 1.6317),  # 1
    (-14.3878, 0.1, None),
    (1.8321, 1.352, 1.586),
    (-11.7833, -0.009, None),
    (INF, 0.71, None),  # 5
    (-2.0065, 0.576, 1.6317),
    (-5.4034, 0.338, None),
    (2.7493, 0.696, 1.5311),
    (27.7965, 0.5, None),
    (-7.6088, 0.402, 1.5311),  # 10
    (2.9915, 0.505, None),
    (INF, 0.15, 1.5168),
    (INF, 0.086, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8908289B2/example-7")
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
