"""Miniature camera lens, 3 elements, 2.32 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.10746, -0.18523, 3.4838, -17.857, 31.795, -0.031247, 0.0, 0.0),
    3: (0.025295, -0.14478, 0.43885, -3.8654, -96.032, 5.2353e-08, 0.0, 0.0),
    4: (-21.909, -0.75315, -3.2259, 13.873, 62.91, -1534.4, 0.0, 0.0),
    5: (-1.0, -0.40844, 2.6321, -0.1861, -9.123, 22.304, 0.0, 0.0),
    6: (-1.0, -1.0472, 1.0981, -0.34583, -0.88034, -0.16604, 9.6387, 23.339),
    7: (-2.4052, -0.29807, 0.20817, -0.27093, 0.13623, 0.012179, -0.036405, 0.0074516),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.121, None),  # 1
    (0.686, 0.447, 1.544),
    (3.288, 0.153, None),
    (-2.324, 0.357, 1.64),
    (38.986, 0.166, None),  # 5
    (-81.037, 0.944, 1.544),
    (2.887, 0.2, None),
    (INF, 0.2, 1.517),
    (INF, 0.164, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8786964B2/embodiment-4")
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
