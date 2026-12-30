"""Projection lens for a television tube, 102.628 mm, F/1.2. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.0002777, 0.0, -2.211e-07, 0.0, -4.175e-11, 0.0, 2.75e-15, 0.0, -2.111e-18),
    4: (0.0, 0.0, 0.0, 4.302e-10, 0.0, 1.452e-13, 0.0, 2.258e-17, 0.0, 9.156e-21),
    6: (0.0, 0.0, -1.4e-06, 6.216e-07, 2.759e-10, -4.016e-10, -8.725e-13, 2.401e-13, -6.806e-17, -5.141e-17),
    7: (0.0, 0.0, 0.0, -4.078e-09, 0.0, 6.048e-12, 0.0, 2.721e-15, 0.0, 1.242e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (120.647, 11.99, 1.49375),  # 1
    (1098.831, 61.56, None),
    (816.601, 19.43, 1.60548),
    (-111.921, 0.12, None),
    (71.218, 19.82, 1.49375),  # 5
    (85.199, 49.68, None),
    (-59.534, 5.0, 1.51825),
    (INF, 0.17, None),
    (INF, 6.1, 1.442),
    (INF, 10.9, 1.54212),  # 10
    (5000.0, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4682861A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
