"""Miniature camera lens, 4 elements, 2.964 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.12, 0.013, 0.0266, 0.151, -0.154, -0.205, 2.63, -3.72, 3.33, 2.59),
    4: (16.3, 0.032, 0.271, -0.996, 1.63, -2.38, 71.2, -3.52, -41.3, -528.0),
    5: (10.4, -0.411, 0.307, -4.63, 9.15, -4.59, -71.4, -25.1, -65.2, -188.0),
    8: (-36000.0, -0.0372, -0.136, 0.0558, 0.00295, -0.0145, -0.00484, 0.00432, 0.00228, -0.00137),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.808, 0.489, 1.5071),  # 1
    (INF, 0.3, 1.6492),
    (INF, 0.08, 1.5737),
    (2.301, 0.373, None),
    (-1.948, 0.1, 1.5071),  # 5
    (INF, 0.695, 1.6492),
    (INF, 0.68, 1.5071),
    (18.783, 0.463, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7841785B2/example-5")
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
