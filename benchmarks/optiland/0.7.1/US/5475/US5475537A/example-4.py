"""Coupling lens and objective for optical discs, example 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 3
EPD = 0.2  # no value depends on it
DISTANCE = 9.5532  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.83508, 0.0016268, -0.00018039, -2.7708e-06, -5.8152e-06),
    4: (-10.793, 7.2427e-05, -0.0002499, -5.2212e-06, 3.3866e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-26.982, 1.5, 1.51072),  # 1
    (-10.584, 9.7, None),
    (2.12, 2.55, 1.5031),
    (-3.597, 0.5, None),
    (INF, 1.25, 1.51072),  # 5
    (INF, 0.9478, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5475537A/example-4")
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
