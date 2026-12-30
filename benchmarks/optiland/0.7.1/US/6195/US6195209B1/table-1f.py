"""Projection lens with small lateral color for a small panel, 13.4 mm, F/3, table 1F. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 0.67  # no value depends on it
DISTANCE = 990.756  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.8835e-07, 8.6676e-09, -7.2453e-11, 6.4925e-14, 1.3523e-16, -8.8201e-20),
    2: (-0.87623, 2.4575e-05, -3.7278e-08, 1.5002e-09, -7.8715e-12, -1.4516e-14, 1.2247e-16),
    13: (0.0, 1.3615e-05, 2.073e-08, -1.4448e-10, 6.7018e-13, -1.523e-15, 1.9444e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (93.5739, 3.32, 1.49174),  # 1
    (10.989, 17.65325, None),
    (-92.4844, 1.66, 1.713),
    (50.9108, 5.395, 1.69894),
    (-37.1377, 15.97087, None),  # 5
    (INF, 16.67433, None),
    (INF, 7.885, 1.48749),
    (-17.5555, 1.66, 1.80518),
    (-46.0739, 0.415, None),
    (71.5714, 8.3, 1.58913),  # 10
    (-31.645, 0.415, None),
    (-315.3373, 4.98, 1.5333),
    (-47.4483, 5.58566, None),
    (INF, 30.0, 1.5168),
    (INF, 2.75, 1.45846),  # 15
    (INF, 5.01569, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195209B1/table-1f")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
