"""Miniature camera lens, 4 elements, 2.01 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.08832, -0.04766, 0.0),
    4: (0.0, -0.14555, -0.54508, 0.960121),
    5: (0.0, -0.37039, 0.682588, -1.12085),
    8: (0.0, 0.015156, 0.007652, -0.12461),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.741113, 0.0947, 1.5901),  # 1
    (INF, 0.5, 1.474),
    (INF, 0.0698, 1.4825),
    (-159.076, 0.669, None),
    (1.747604, 0.13, 1.5901),  # 5
    (INF, 0.5, 1.474),
    (INF, 0.12, 1.4431),
    (2.810275, 0.7, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7474480B2/embodiment-1")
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
