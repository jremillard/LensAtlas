"""US5216545A/embodiment-4: microscope objective, 6 elements, 8.374 mm, NA 0.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 7.70408

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.5105e-05, 2.4301e-07, -8.8068e-09, -9.8158e-11),
    9: (0.0, 0.012599, 0.0033382, -0.00081978, 0.00086799),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (40.9569, 2.7, 1.618),  # 1
    (-14.6711, 1.31, 1.744),
    (147.5105, 20.715, None),
    (12.8008, 3.2, 1.618),
    (-9.7602, 1.02, 1.74),  # 5
    (137.6139, 0.1, None),
    (5.8065, 2.32, 1.883),
    (INF, 4.8975, 1.7618),
    (3.9653, 1.895, None),
    (INF, -0.307, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US5216545A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
            is_stop=i == min(STOP, len(rows)),
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
