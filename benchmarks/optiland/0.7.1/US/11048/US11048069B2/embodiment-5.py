"""Projection lens, 3 elements, 3.32 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.427, 0.07257, 0.63574, -3.1342, 9.2565, -13.418, 7.8435),
    4: (8.6277, 0.063908, 1.0942, -6.5774, 23.184, -40.105, 28.312),
    7: (-9.8914, -3.1655, 7.6637, -32.235, -233.06, 2186.8, -6600.6),
    8: (-0.11397, -0.057074, -0.044205, -0.14866, 1.7859, -4.3121, 3.212),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (INF, 0.0, None),
    (2.007, 0.339, 1.65),
    (2.87, 0.098, None),
    (0.915, 0.477, 1.73),  # 5
    (1.068, 1.195, None),
    (-0.822, 0.845, 1.65),
    (-0.801, 0.6, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11048069B2/embodiment-5")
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
