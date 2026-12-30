"""Objective lens for blue-laser discs, one element, 0.587 mm, NA 0.851. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.029  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.52, 0.1955, 0.590739, 1.92388, 0.766906, 18.6683),
    2: (0.0, 4.9334, -36.6495, 101.985, 207.627, -1393.25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.458, 0.644, 1.7625),  # 1
    (-7.582, 0.168, None),
    (INF, 0.1, 1.62231),
    (INF, 0.0001874, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6819504B2/embodiment-4")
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
