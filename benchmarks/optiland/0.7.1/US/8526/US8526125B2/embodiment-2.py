"""Miniature camera lens, 2 elements, 1.34 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.067  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.22, -1.18, 64.2, -1800.0, 26400.0, -180000.0, 436000.0, 0.0),
    3: (-28.1, 1.26, 11.0, -67.1, 97.1, 1280.0, -3910.0, 0.0),
    4: (-22.7, 0.367, -8.6, 6.87, 47.3, 181.0, -1110.0, -623.0),
    5: (-4.08, -0.704, -1.03, 5.56, -18.4, 5.76, 85.8, -131.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.026, None),  # 1
    (0.604, 0.487, 1.53),
    (0.894, 0.195, None),
    (0.779, 0.375, 1.53),
    (1.605, 0.419, None),  # 5
    (INF, 0.21, 1.517),
    (INF, 0.01, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US8526125B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
print(json.dumps(out))
