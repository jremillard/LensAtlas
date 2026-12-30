"""Miniature camera lens, 3 elements, 3.88 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 0.071601115, 0.0098254298, 0.030663971, 0.0057634682),
    2: (-2.688061, 0.056715468, 0.2923955, -0.6067898, 0.0),
    3: (0.462812, -0.046354069, 1.0887971, -2.6668051, 3.3613864),
    4: (0.1123836, 0.019152606, 0.04552446, 0.0028285403, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.302729, 1.0, 1.5435),  # 1
    (2.455596, 0.7, None),
    (-0.9016507, 0.6, 1.5854),
    (-1.292029, 0.15, None),
    (4.69296, 1.087694, 1.7725),  # 5
    (INF, 1.573914, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7236314B2/embodiment-2")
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
