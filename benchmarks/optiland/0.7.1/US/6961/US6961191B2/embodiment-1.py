"""Miniature camera lens, 3 elements, 6.13 mm, f/4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-3.3107, 0.0, -0.041808, 0.0, 0.013571, 0.0, -0.0018601, 0.0, 0.00014069),
    4: (-3.2145, 0.0, -0.067017, 0.0, 0.030785, 0.0, -0.0067234, 0.0, 0.00056865),
    5: (-3.3181, -0.0012792, -0.037406, 0.02996, -0.012381, 0.0066544, -0.0034, 0.00095797, -0.00010389),
    6: (-1.9217, 0.023564, -0.054381, 0.0078752, 0.0082521, -0.0023741, -0.0009, 0.00051435, -7.0501e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.6684, 2.0, 1.48749),  # 1
    (46.1708, 1.76, None),
    (-1.3669, 1.0, 1.50869),
    (-1.7581, 0.1, None),
    (2.4462, 1.65, 1.50869),  # 5
    (3.0652, 1.84, None),
    (INF, 1.0, 1.5168),
    (INF, -0.001066, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6961191B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
