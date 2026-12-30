"""Disc reading optics, 2 lenses, NA 0.55, for a substrate of 0.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.635  # um
STOP = 4
EPD = 0.12  # no value depends on it
DISTANCE = 0.55  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.03174, 0.00082371, 0.00021896, -4.7237e-06, 1.184e-05, -2.131e-06),
    5: (-1.7574, 0.018932, -0.0012233, 0.00018861, -9.3147e-06, 0.0),
    6: (-9.20981, 0.0061162, -0.00015274, -0.00014276, 1.7874e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 3.0, 1.514546),  # 1
    (INF, 16.2, None),
    (-2.9942, 1.3, 1.4981),
    (-3.0208, 1.5, None),
    (1.9095, 2.7, 1.4981),  # 5
    (-2.9131, 1.162, None),
    (INF, 0.8, 1.58),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5754513A/example-5-thin-disc")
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
