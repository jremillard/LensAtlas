"""Miniature camera lens, 3 elements, 1.66 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.083  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.0659558, -0.207534, -4.79786, 19.8405, -31.6355, -6.88757, 0.0),
    2: (0.0, 0.211554, -4.55336, 33.3125, -177.722, 2.91273e-05, 0.0, 0.0),
    4: (-1.0, 0.0351833, 1.42755, -23.2877, 105.266, 2.9125e-05, 0.0, 0.0),
    5: (-1.0, -0.383937, 2.58638, -15.1992, 32.9019, -25.7894, -0.760266, 0.0),
    7: (-12.6548, -0.0110423, -1.18052, 1.18837, 11.8758, -50.0173, -10.4396, 162.333),
    8: (-1.0, -2.0483, 6.48125, -15.9166, 21.1496, -13.9605, 6.03024, 3.02879),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.731593, 0.262, 1.64),  # 1
    (0.443276, 0.237, None),
    (INF, 0.0, None),
    (1.993817, 0.928, 1.544),
    (-0.573148, -0.009, None),  # 5
    (INF, 0.039, None),
    (0.951903, 0.23, 1.64),
    (0.542003, 0.7, None),
    (INF, 0.3, 1.517),
    (INF, 0.408, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9007701B2/embodiment-2")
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
