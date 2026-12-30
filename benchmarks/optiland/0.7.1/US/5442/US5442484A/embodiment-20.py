"""Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 20. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (205.302614, -1.43209e-07, 4.36306e-11, 3.52016e-15, 4.59394e-18),
    16: (2243.146704, 3.01114e-07, 3.95417e-12, 2.12312e-14, 5.05731e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (217.01481, 13.73, 1.6968),  # 1
    (823.26087, 0.1, None),
    (155.37376, 2.2, 1.61293),
    (57.95555, 21.52, None),
    (318.80893, 2.2, 1.63854),  # 5
    (65.59215, 97.0, None),
    (635.45623, 7.0, 1.80518),
    (-123.42112, 5.29, None),
    (INF, 65.49, None),
    (-66.86998, 2.2, 1.80518),  # 10
    (113.84212, 24.08, 1.713),
    (-60.77909, 0.1, None),
    (142.83715, 16.21, 1.6968),
    (-180.0848, 0.1, None),
    (-1125.93847, 2.2, 1.5254),  # 15
    (-3193.16731, 20.0, None),
    (INF, 71.0, 1.5168),
    (INF, 16.51368, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-20")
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
