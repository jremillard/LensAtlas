"""Coupling lens and objective for optical discs, NA 0.85, 405 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.062  # no value depends on it
DISTANCE = 9.531  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.53298, 0.00342156, 0.00133722, -0.00041474, 0.00025716, 0.0, 0.0, 0.0),
    4: (-0.456357, 0.000712833, -0.000604365, 0.000898662, -0.00133726, 0.000785181, -0.000223083, 1.99958e-05),
    5: (-219.931, -0.096206, -0.200434, 0.741851, -0.292121, -0.000252226, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-11.0466, 0.8, 2.34749),  # 1
    (1.55601, 2.0, 1.71548),
    (-1.99414, 5.0, None),
    (2.3, 3.65, 2.15857),
    (-2.73024, 0.2, None),  # 5
    (INF, 0.1, 1.6195),
    (INF, -0.0001492, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6512640B2/example-27")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
