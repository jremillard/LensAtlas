"""Miniature camera lens, 3 elements, 3.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-81.2346, -0.16822, 0.25291, -0.79239, 0.72511),
    3: (-3.4464, -0.11481, 0.014273, -0.0019287, -0.0027564),
    4: (0.0, -0.032122, -0.001409, 0.0012145, 0.0022021),
    5: (-5.3622, 0.012231, 0.0059299, -0.013334, 0.0047568),
    6: (0.0, -0.064796, 0.07854, -0.027986, 0.0028273),
    7: (-2.5423, -0.027889, -0.0019066, 0.0088761, -0.0020576),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (-5.7501, 1.5214, 1.64),
    (-0.8591, 0.1, None),
    (9.57, 0.6, 1.71736),
    (0.8679, 0.6846, None),  # 5
    (66.8603, 1.2746, 1.52542),
    (-1.9604, 0.2, None),
    (INF, 2.0, 1.51633),
    (INF, 0.1502, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7301712B2/example-2")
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
