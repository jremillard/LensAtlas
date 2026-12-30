"""Reproduction lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.916888, 2.43391e-06, -1.25226e-08, -9.68957e-11, 1.57001e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.347, 6.654, 1.72916),  # 1
    (89.226, 2.941, 1.78472),
    (40.127, 0.1, None),
    (15.059, 3.002, 1.84666),
    (10.46, 9.981, None),  # 5
    (-8.3, 2.437, 1.74077),
    (-10.919, 0.1, None),
    (-111.195, 1.0, 1.68893),
    (64.854, 5.657, 1.72916),
    (-20.311, 27.735, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 0.126078, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-5")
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
