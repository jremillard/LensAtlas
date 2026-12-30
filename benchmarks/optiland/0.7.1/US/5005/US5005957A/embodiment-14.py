"""Endoscope objective, 6 elements, 1 mm, f/6.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.15361, 4.9078e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1638, 1.769),  # 1
    (INF, 0.1092, None),
    (3.8668, 0.2731, 1.8061),
    (0.426, 0.2185, None),
    (INF, 0.8806, 1.8061),  # 5
    (INF, 1.9593, 1.8061),
    (-1.7675, 0.1638, None),
    (2.7768, 1.0923, 1.60311),
    (-0.965, 0.2185, 1.84666),
    (-1.5214, 0.9508, None),  # 10
    (-0.5796, 0.3277, 1.78472),
    (INF, 0.6881, 1.6968),
    (-1.0103, 1.292459, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5005957A/embodiment-14")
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
