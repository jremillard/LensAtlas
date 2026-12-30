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
    1: (-0.007909, -4.56267e-07, 9.40804e-10, -7.66816e-13, -6.8056e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.418, 6.425, 1.72916),  # 1
    (101.873, 2.52, 1.78472),
    (38.149, 0.1, None),
    (13.415, 2.794, 1.84666),
    (9.833, 10.434, None),  # 5
    (-8.391, 2.419, 1.74077),
    (-11.016, 0.1, None),
    (-95.624, 1.0, 1.68893),
    (72.151, 5.526, 1.72916),
    (-20.171, 27.193, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.01695, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-1")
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
