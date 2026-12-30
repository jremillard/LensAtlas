"""Miniature camera lens, 3 elements, 4.1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (6.53519, -0.0875681, -0.109551, 0.0604964, -0.345418),
    3: (-11.0076, -0.448064, 0.577645, -0.663715, 0.292539),
    4: (-3.25374, -0.499765, 1.04344, -1.24046, 0.578701),
    5: (-2.38572, -0.0100182, 0.115899, -0.0642586, 0.0135901),
    6: (-7.76116, 0.00584699, 0.000580957, -0.000215246, 2.48015e-05),
    7: (-40.997, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.18, None),  # 1
    (2.284, 1.4, 1.58913),
    (-1.379, 0.27, None),
    (-0.652, 0.8, 1.81474),
    (-2.937, 0.2, None),  # 5
    (1.472, 1.25, 1.58913),
    (5.97, 1.89, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035023B2/example-18")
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
