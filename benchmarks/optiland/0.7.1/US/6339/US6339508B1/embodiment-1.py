"""US6339508B1/embodiment-1: camera lens, 5 elements, 9.88 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 9.88 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8
    5: (0.0, 6.18542e-05, 3.07784e-07, 0.0),
    10: (0.0, 0.000492151, -3.57904e-06, 4.22919e-08),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (42.746, 1.8, (1.48749, 70.23)),  # 1
    (9.841, 21.36, None),
    (INF, 5.09, None),  # 3: stop
    (96.67, 4.16, (1.6935, 53.2)),
    (-14.943, 0.08, None),  # 5
    (9.051, 6.95, (1.62041, 60.29)),
    (-33.014, 0.98, (1.80518, 25.42)),
    (5.859, 4.21, None),
    (-51.618, 5.06, (1.58913, 61.28)),
    (-7.361, 1.5, None),  # 10
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 1.6, (1.54771, 62.84)),
    (INF, 2.4267, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6339508B1/embodiment-1")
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
