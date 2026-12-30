"""Camera lens, 5 elements, 7 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0011857, 2.7076e-05, 1.0215e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.0174, 1.0, 1.51633),  # 1
    (2.6323, 1.2006, None),
    (INF, 6.7, 1.8061),
    (INF, 0.55, None),
    (-28.1871, 4.3298, 1.51633),  # 5
    (-6.0338, 2.7713, None),
    (30.2102, 3.0, 1.51633),
    (-12.7211, 0.2, None),
    (26.8942, 4.0, 1.51633),
    (-6.6346, 1.5, 1.80518),  # 10
    (-28.4755, 2.217, None),
    (INF, 1.6, 1.51633),
    (INF, 4.4, 1.54771),
    (INF, 0.6, None),
    (INF, 1.31, 1.48749),  # 15
    (INF, 0.999673, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5648835A/embodiment-5")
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
