"""US7085067B2/embodiment-1: zoom lens, 3 elements, 3.2 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.2 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8
    1: (0.0, 0.0008089, 0.00018554, -2.5309e-05),
    3: (0.0, -0.0088931, 0.0022701, 0.0),
    4: (0.0, 0.019638, 0.0, 0.0081377),
    5: (0.0, -0.0064072, 0.0, -0.00048617),
    6: (0.0, 0.019293, 0.0, -0.00060999),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (-12.149, 1.0, (1.49176, 57.4)),  # 1
    (3.273, 2.81, None),
    (1.943, 1.77, (1.48749, 70.2)),  # 3: stop
    (-8.39, 1.2, None),
    (28.031, 1.0, (1.49176, 57.4)),  # 5
    (-23.146, 2.05, None),
    (INF, 0.8, (1.51633, 64.1)),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7085067B2/embodiment-1")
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
