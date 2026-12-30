"""Miniature camera lens, 4 elements, 4.6 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.3333, 0.007381, 0.0055, -0.003316, 0.001397),
    5: (1.018, 0.02969, 0.01226, 0.004661, 0.004232),
    6: (0.0, 0.02862, -0.03892, 0.0051, 0.0005553),
    7: (-1.111, 0.06348, -0.0232, 0.003306, 0.0),
    8: (-44.907, -0.06466, 0.02447, -0.003903, 0.0002297),
    9: (-6.812, -0.04324, 0.007817, -0.000952, 3.776e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.786, 0.6, 1.583),  # 1
    (144.886, 0.1, None),
    (INF, 0.1, None),
    (-100.0, 0.5, 1.589),
    (2.999, 0.98, None),  # 5
    (-4.991, 0.9, 1.53),
    (-1.643, 0.1, None),
    (3.546, 0.65, 1.53),
    (1.283, 0.72, None),
    (INF, 0.15, 1.519),  # 10
    (INF, 0.5, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7995292B2/table-5")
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
