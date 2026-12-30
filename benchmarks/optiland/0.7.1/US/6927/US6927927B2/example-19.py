"""Miniature camera lens, 3 elements, 3.469 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00087958, 0.0042137, -0.00016799, -0.00019193),
    2: (0.0, 0.0093253, 0.15533, -0.24491, 0.13194),
    4: (0.0, -0.098391, 0.094609, -0.1752, 0.12094),
    5: (0.0, 0.044653, 0.055013, -0.12054, 0.11213),
    6: (-0.86847, 0.36562, 0.16321, -0.11039, 0.086597),
    7: (-0.83718, 0.15658, 0.066062, -0.028592, 0.0075366),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.173, 1.103, 1.53048),  # 1
    (2.584, 0.602, None),
    (INF, 0.328, None),
    (6.726, 1.283, 1.53048),
    (-1.16, 0.736, None),  # 5
    (-0.459, 0.738, 1.5834),
    (-0.68, 0.3, None),
    (INF, 0.5, 1.5168),
    (INF, 0.48496, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6927927B2/example-19")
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
