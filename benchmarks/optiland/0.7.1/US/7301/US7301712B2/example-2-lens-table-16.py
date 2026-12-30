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
    2: (2.0583, -0.1983, 0.18892, -0.99116, 0.79724),
    3: (-3.0167, -0.18704, -0.030791, 0.084573, -0.09181),
    4: (0.0, -0.022863, 0.053472, 0.0021013, -0.011119),
    5: (-5.5091, -0.0056563, 0.033297, -0.0068881, -0.001794),
    6: (0.0, -0.04485, 0.025395, -0.0074272, 0.00067279),
    7: (-21.8659, -0.032435, 0.013768, -0.0024795, -8.244e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (-11.2515, 1.0585, 1.52542),
    (-0.7488, 0.1029, None),
    (-10.6642, 0.6, 1.58423),
    (0.8605, 0.6195, None),  # 5
    (4.8797, 1.1406, 1.6516),
    (-3.7876, 0.5, None),
    (INF, 1.0, 1.51633),
    (INF, 0.469, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7301712B2/example-2-lens-table-16")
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
