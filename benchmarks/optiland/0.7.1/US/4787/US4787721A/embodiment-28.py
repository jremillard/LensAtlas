"""Camera lens, 6 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -1.3886e-06, -3.8608e-10, 9.7229e-13, -1.1551e-15, 6.6975e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (45.403, 12.56, 1.7425),  # 1
    (132.774, 4.8, None),
    (-149.674, 4.82, 1.76182),
    (116.804, 6.43, None),
    (1045.401, 4.43, 1.4914),  # 5
    (157.516, 2.99, None),
    (70.073, 9.07, 1.6405),
    (-102.031, 12.59, None),
    (-1513.362, 6.04, 1.67003),
    (-87.088, 10.07, None),  # 10
    (-33.249, 4.53, 1.51763),
    (-453.98, 37.195856, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-28")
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
