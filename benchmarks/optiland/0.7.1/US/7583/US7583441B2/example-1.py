"""US7583441B2/example-1: camera lens, 13 elements, 57.634 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 57.634 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    1: (0.0, -5.28031e-06, -1.08639e-09, 3.0605e-11, -8.16631e-14, 7.11577e-17),
    24: (0.0, 1.38831e-06, -5.92801e-09, -9.25603e-12, 2.38886e-13, -6.26447e-16),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1932.81465, 1.49487, (1.651597, 58.55)),  # 1
    (31.13551, 9.00143, None),
    (205.68949, 3.92331, (1.806098, 40.92)),
    (-42.70953, 0.18255, None),
    (43.05081, 6.18282, (1.651597, 58.55)),  # 5
    (-45.09328, 1.8368, (1.84666, 23.78)),
    (1086.82486, 1.64598, None),
    (317.64997, 1.39107, (1.834807, 42.72)),
    (30.27889, 3.8627, None),
    (-30.52061, 2.50425, (1.651597, 58.55)),  # 10
    (32.242, 8.02303, (1.799516, 42.22)),
    (-30.92281, 9.23727, None),
    (INF, 20.41087, None),  # 13: stop
    (84.23539, 3.84201, (1.603112, 60.64)),
    (-48.37233, 0.12621, None),  # 15
    (59.95165, 4.70546, (1.58913, 61.14)),
    (-41.4104, 1.17092, (1.84666, 23.78)),
    (1069.69215, 1.37891, None),
    (210.78955, 1.17092, (1.754998, 52.32)),
    (24.74252, 2.98722, None),  # 20
    (28.58623, 3.32356, (1.755199, 27.51)),
    (45, 2.38804, None),
    (54.72372, 1.97583, (1.517417, 52.43)),
    (51.19978, 37.4882, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7583441B2/example-1")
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
