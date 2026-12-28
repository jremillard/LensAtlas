"""US7139129B2/example-1: camera lens, 7 elements, 10.64 mm, f/3.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 10.64 / 3.54

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (0.0, 0.00065827515, -1.9707352e-05, 2.7504984e-07, -1.8864547e-09),
    2: (0.0, 0.00052332489, -7.7608889e-06, -6.5727495e-07, 0.0),
    3: (0.0, 1.5198955e-05, 4.7645959e-06, -2.109283e-07, 0.0),
    10: (0.0, -0.00040606058, -5.054204e-05, -6.9204997e-06, 0.0),
    11: (0.0, 0.001767578, -6.9367389e-06, -1.0756071e-05, 0.0),
    12: (0.0, -0.00053378966, 4.0002221e-05, -1.5785796e-06, 0.0),
    13: (0.0, -0.00044715137, 6.0968912e-06, 1.1947368e-06, -7.4835983e-08),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (-40.214, 1.8, (1.53048, 55.72)),  # 1
    (6.703, 3.5, None),
    (11.18, 2.4, (1.62017, 24.01)),
    (23.002, 6.886, None),
    (INF, 1.0, None),  # 5: stop
    (7.118, 3.5, (1.83481, 42.72)),
    (-12.681, 0.01, (1.514, 42.83)),
    (-12.681, 1.2, (1.80518, 25.46)),
    (8.691, 1.2, None),
    (5.234, 1.8, (1.53048, 55.72)),  # 10
    (6.338, 8.076, None),
    (19.777, 2.6, (1.53048, 55.72)),
    (-33.303, 3.106, None),
    (INF, 1.0, (1.54426, 69.6)),
    (INF, 1.0736, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7139129B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
