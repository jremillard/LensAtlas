"""Miniature camera lens, 3 elements, 1.16 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.058  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-55.472, -0.48228, -5.237, 14.252, 0.0, 0.0, 0.0),
    2: (-22.584, -2.588, 9.9413, -2.8688, 0.0, 0.0, 0.0),
    4: (-1.933, -1.378, -12.585, -466.97, 16829.0, -94560.0, 0.0),
    5: (-12.134, -15.378, 188.95, -1780.8, 10315.0, -22990.0, 0.0),
    6: (-0.90117, -4.6457, 16.834, -51.818, 90.692, -58.273, -14.871),
    7: (-4.832, -1.3271, 2.8468, -5.8304, 4.0911, 5.2831, -7.3697),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.746, 0.318, 1.535),  # 1
    (-1.07, 0.02, None),
    (INF, 0.247, None),
    (-0.394, 0.2, 1.607),
    (-0.38, 0.154, None),  # 5
    (0.542, 0.17, 1.64),
    (0.451, 0.25, None),
    (INF, 0.21, 1.517),
    (INF, 0.403, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9146378B2/example-5")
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
