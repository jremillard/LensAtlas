"""Endoscope objective, 2 elements, 0.586 mm, f/2.822. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.029  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (27.759809, -0.4360434, -483.5128, 12200.48, 327859.2, -10549690.0),
    2: (-2.351084, -3.402961, -41.21543, 627.0839, -5692.451, 23061.26),
    3: (45.06224, -1.409672, -56.34296, 127.878, 1645.103, -5311.689),
    4: (0.449844, -2.344056, -32.54907, 153.5844, -338.6175, 206.071),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1.976923, 0.496712, 1.851),  # 1
    (-0.380989, 0.019344, None),
    (3.204712, 0.299125, 1.545),
    (0.646387, 0.15, None),
    (INF, 0.21, 1.517),  # 5
    (INF, 0.098817, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12019232B2/embodiment-2")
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
