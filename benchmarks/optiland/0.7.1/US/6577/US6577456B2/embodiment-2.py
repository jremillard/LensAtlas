"""Miniature camera lens, 2 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.5975, -0.27993, 0.098286, 0.02402, 0.0012487),
    2: (-23.2863, 1.7026, 0.34371, 0.0041703, 3.0642e-05),
    3: (-11.6032, 3.3371, -3.4891, -0.013421, 0.015964),
    4: (11.8586, 0.74988, -1.0254, -0.084053, -0.0089622),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.5132, 0.3872, 1.50848),  # 1
    (0.7598, 0.0553, None),
    (0.8362, 0.5809, 1.497),
    (-2.2141, 0.361927, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6577456B2/embodiment-2")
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
