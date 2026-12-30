"""Miniature camera lens, 2 elements, 2.8 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0565682, -0.043467, 0.0612345, -0.0241562),
    2: (0.0, 0.121056, -0.233749, 0.58, -0.523491),
    4: (0.0, -0.254885, 1.14087, -6.49698, 10.1318),
    5: (0.0, 0.0308026, -0.115545, 0.312976, -0.296686),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.259, 0.7, 1.8061),  # 1
    (4.187, 0.25, None),
    (INF, 0.37, None),
    (-1.862, 1.14, 1.713),
    (-1.2, 0.64, None),  # 5
    (INF, 2.34, 1.5168),
    (INF, 0.7, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6181477B1/embodiment-2")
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
