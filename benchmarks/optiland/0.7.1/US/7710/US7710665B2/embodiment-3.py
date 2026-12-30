"""Miniature camera lens, 5 elements, 5.699 mm, f/2.8. Optiland 0.7.1.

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
    1: (-1.0428486, 0.0044918087, -0.0018359361, 0.0020892503, -0.0016205444, 0.0, 0.0),
    2: (-9.8553664, 0.0025552261, -0.0037689347, 0.003045973, -0.0020917233, 0.0, 0.0),
    6: (-6.1668088, -0.0031238987, -0.017622739, 0.0029731584, -0.0002611748, -2.4227073e-06, 0.0),
    7: (-5.4585377, -0.071119551, 0.020222929, -0.004091367, -0.00065337347, 0.00035863311, 0.0),
    8: (-118.65263, -0.062162238, 0.0074483816, 0.004787794, -0.001925426, 0.00027713874, -1.4242005e-05),
    9: (-10.484067, -0.038477969, 0.0082158158, -0.0012012904, 8.4357363e-05, -2.6663693e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.735, 0.75, 1.583),  # 1
    (-7.689, 0.06, None),
    (-13.023, 0.75, 1.697),
    (-3.88, 0.35, 1.62),
    (3.86, 1.13, None),  # 5
    (-9.81, 0.96, 1.53),
    (-1.323, 0.23, None),
    (-4.397, 0.72, 1.53),
    (2.176, 1.0, None),
    (INF, 0.145, 1.5168),  # 10
    (INF, 0.725, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7710665B2/embodiment-3")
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
