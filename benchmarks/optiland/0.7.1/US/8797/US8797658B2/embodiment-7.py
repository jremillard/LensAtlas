"""Miniature camera lens, 3 elements, 2.06 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.131, 0.11183, 0.37176, -2.4639, 10.791, -153.86, 0.0, 0.0),
    3: (-90.0, -0.49794, -2.9598, 23.642, -227.36, 495.85, 0.0, 0.0),
    4: (-1.4852, -0.30065, -19.061, 263.07, -1668.6, 3580.2, 0.0, 0.0),
    5: (0.53895, -1.7663, 9.9039, -28.59, 75.109, -128.54, 103.41, 0.0),
    6: (-3.3224, -2.3157, 5.6956, -8.1336, 6.598, -2.2543, 0.0, 0.0),
    7: (-1.5308, -1.6323, 2.8719, -3.3637, 1.7801, 0.45016, -1.0778, 0.38643),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.086, None),  # 1
    (0.786, 0.405, 1.544),
    (-33.495, 0.231, None),
    (-0.876, 0.498, 1.64),
    (-3.393, 0.17, None),  # 5
    (0.745, 0.419, 1.544),
    (0.76, 0.35, None),
    (INF, 0.15, 1.517),
    (INF, 0.248, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8797658B2/embodiment-7")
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
