"""Miniature camera lens, 5 elements, 5.698 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.4045497, 0.00084451792, -0.00042054495, 5.749399e-05, -0.00015115517, 0.0, 0.0),
    2: (-2.1786858, 0.0026788989, -0.0003305756, -2.249652e-05, -0.00012208045, 0.0, 0.0),
    6: (-5.7449311, -0.0055557284, -0.0039961728, 0.0023856754, 0.0003787786, -0.00011866362, 0.0),
    7: (-4.3589901, -0.066061728, 0.024625322, -0.0055145594, 0.00068396704, 3.6316273e-05, 0.0),
    8: (-276.30058, -0.038168355, 0.0020033801, 0.0045665379, -0.0018587805, 0.00029309567, -1.6259895e-05),
    9: (-8.0532088, -0.028782443, 0.0055680728, -0.00076609817, 4.9680791e-05, -1.3306263e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.504, 1.31, 1.583),  # 1
    (-8.515, 0.06, None),
    (-970.48, 0.75, 1.697),
    (-3.286, 0.4, 1.626),
    (4.029, 0.59, None),  # 5
    (-6.189, 1.5, 1.53),
    (-1.242, 0.1, None),
    (-6.7, 1.02, 1.53),
    (1.825, 1.0, None),
    (INF, 0.145, 1.5168),  # 10
    (INF, 0.74, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7710665B2/embodiment-7")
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
