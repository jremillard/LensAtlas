"""Miniature camera lens, 4 elements, 4.76 mm, f/2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-16.0232, -0.0258667, -0.00627441, -0.00379239, -1.5102e-05, 0.0),
    3: (1.31541, -0.00383529, 0.0038589, -0.00136533, -9.588e-06, 0.0),
    4: (8.28411, -0.0278721, 0.0122904, -0.00130477, -0.00015753, 0.0),
    5: (-2.78259, -0.0100014, 0.00588976, -7.58e-07, -0.000233271, 0.0),
    6: (-1.03137, 0.031241, -0.0139736, 0.00337748, -0.000167508, 0.0),
    7: (-3.00934, -0.0234895, 0.00191668, 0.000123258, -0.000113478, 3.6866e-05),
    8: (-6.11849, -0.0319619, 0.00589726, -0.000975743, 0.0001131, -6.274e-06),
    9: (-4.34065, -0.0250101, 0.00452276, -0.000689189, 5.7043e-05, -2.046e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (9.679, 1.21, 1.6898),
    (-2.675, 0.1, None),
    (8.547, 0.55, 1.8331),
    (2.572, 1.0, None),  # 5
    (-2.862, 1.18, 1.53175),
    (-1.365, 0.1, None),
    (2.866, 0.83, 1.53175),
    (1.209, 1.0, None),
    (INF, 1.0, 1.5163),  # 10
    (INF, 0.211836, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8315000B2/table-3")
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
