"""Projection lens, 5 elements, 35 mm, f/4.8. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6
    9: (-1.0, -2.0896e-07, -5.4739e-10),
    10: (-1.0, -1.9932e-06, -3.4538e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.939, 2.67, 1.51633),  # 1
    (9.652, 1.32, None),
    (21.08, 1.16, 1.58913),
    (31.527, 0.88, None),
    (INF, 7.1, None),  # 5
    (311.182, 7.57, 1.58913),
    (-17.465, 1.16, 1.78472),
    (-36.83, 20.49, None),
    (167.478, 1.94, 1.49176),
    (-18.779, 9.218274, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5600488A/embodiment-5")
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
