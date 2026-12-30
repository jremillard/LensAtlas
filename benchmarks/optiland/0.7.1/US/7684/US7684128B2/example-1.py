"""Miniature camera lens, 3 elements, 3.11 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.673941, 0.0254618, -0.0362565, 0.0866766, -0.253919, 0.0),
    2: (0.0, -0.0613822, -0.0682301, -0.288409, 0.349835, 0.0),
    4: (-3.19395, -0.521502, -0.187624, 3.67504, -4.60036, 0.0),
    5: (-0.166409, 0.0931825, -0.202489, 1.60997, -1.01596, 0.0),
    6: (-10.1617, -0.112751, 0.0441318, -0.00455468, 0.0, 0.0),
    7: (-5.91751, -0.0805381, 0.0149231, -0.00423526, 6.08206e-05, 0.000150384),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.2883, 0.529, 1.543),  # 1
    (7.4726, 0.039, None),
    (INF, 0.517, None),
    (-0.84, 0.35, 1.543),
    (-1.02458, 0.409, None),  # 5
    (2.31374, 0.722, 1.543),
    (1.92126, 0.3, None),
    (INF, 0.3, 1.517),
    (INF, 0.532, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7684128B2/example-1")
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
