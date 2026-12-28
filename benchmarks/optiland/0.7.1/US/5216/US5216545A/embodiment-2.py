"""US5216545A/embodiment-2: microscope objective, 6 elements, 8.785 mm, NA 0.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.0822

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 0.0091098, 0.0026588, 0.00019679, 0.00018049),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (26.8542, 2.7, 1.60311),  # 1
    (-11.2306, 1.31, 1.7859),
    (-76.6325, 22.1901, None),
    (10.5455, 3.2, 1.497),
    (-10.7448, 1.02, 1.80518),  # 5
    (-22.4407, 0.1, None),
    (4.7134, 2.32, 1.883),
    (-36.6795, 3.0209, 1.80518),
    (2.7369, 1.0, None),
    (INF, -0.32747, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US5216545A/embodiment-2")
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
