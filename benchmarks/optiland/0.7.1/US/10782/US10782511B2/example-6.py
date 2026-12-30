"""Endoscope objective, 2 elements, 0.262 mm, f/3.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.013  # no value depends on it

ASPHERES = {  # surface: K
    7: (-26.3142,),
    8: (-0.9003,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2, 1.7682),  # 1
    (0.3, 0.1, None),
    (INF, 0.03, None),
    (INF, 0.3, 1.521),
    (INF, 0.01, None),  # 5
    (INF, 0.02, None),
    (0.7186, 0.4, 1.6779),
    (-0.3103, 0.1558, None),
    (INF, 0.3, 1.51633),
    (INF, 0.3, 1.51633),  # 10
    (INF, -1.9e-05, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10782511B2/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            extra = {"conic": ASPHERES[i][0]}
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
