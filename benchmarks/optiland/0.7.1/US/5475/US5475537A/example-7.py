"""Coupling lens and objective for optical discs, example 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 3
EPD = 0.16  # no value depends on it
DISTANCE = 16.2127  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.1638, 0.0025672, 1.2369e-06, -2.8199e-06, -6.2843e-07),
    4: (-19.703, 0.0038477, -0.00099858, 0.00011666, -6.2993e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-12.539, 1.2, 1.51072),  # 1
    (-10.421, 2.02, None),
    (2.855, 3.3, 1.68468),
    (-6.641, 0.1, None),
    (INF, 1.25, 1.51072),  # 5
    (INF, 1.4172, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5475537A/example-7")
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
