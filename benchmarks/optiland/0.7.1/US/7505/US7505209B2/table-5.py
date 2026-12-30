"""Projection lens, 9 elements, 4.78 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.3432, -3.6052e-06, 1.27354e-08, -9.46646e-12, 3.30199e-15),
    2: (-1.43872, -1.33545e-05, 2.88678e-08, -2.30015e-11, 5.53763e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.7719, 4.0, 1.52),  # 1
    (18.5371, 19.1527, None),
    (134.1675, 3.5, 1.59),
    (18.6371, 11.0436, None),
    (920.8331, 2.4, 1.49),  # 5
    (21.1916, 54.4844, None),
    (60.8982, 5.1, 1.81),
    (-150.7991, 39.739, None),
    (24.2223, 6.5, 1.5),
    (-15.0487, 2.0, 1.81),  # 10
    (26.8, 0.8112, None),
    (37.5919, 4.0, 1.49),
    (-23.3023, 2.2391, None),
    (29.9807, 4.0, 1.49),
    (-46.0619, 0.1625, None),  # 15
    (-140.5719, 3.0, 1.85),
    (-47.5584, 3.0465, None),
    (INF, 10.0, 1.52),
    (INF, 4.5, None),
    (INF, 3.0, 1.49),  # 20
    (INF, 0.48, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7505209B2/table-5")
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
