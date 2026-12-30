"""Endoscope objective, 6 elements, 1 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    1: (0.0, 0.022631),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.9125, 0.3843, 1.883),  # 1
    (0.8298, 0.9897, None),
    (INF, 0.3843, 1.53172),
    (INF, 0.1845, None),
    (2.9048, 0.538, 1.72825),  # 5
    (-2.9283, 0.1313, None),
    (INF, 0.291, None),
    (5.4055, 0.701, 1.58913),
    (-0.938, 0.3075, 1.80518),
    (-1.8953, 0.2034, None),  # 10
    (2.6198, 0.538, 1.6583),
    (-11.3821, 0.3328, None),
    (-1.2309, 0.269, 1.80518),
    (-3.616, 0.3714, None),
    (INF, 0.7686, 1.54869),  # 15
    (INF, -0.082585, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4806001A/embodiment-14")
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
