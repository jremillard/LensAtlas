"""US7177087B2/example-1: eyepiece, 3 elements, 48 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 48 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6, A8
    1: (-4.089255, -3.3933e-07, -3.6632e-09, 2.801e-12),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.661677, 9.0, (1.491756, 57.44)),  # 1: stop
    (-41.15129, 0.5, None),
    (-118.852131, 3.5, (1.75513, 27.38)),
    (41.986456, 8.5, (1.5725, 57.55)),
    (-71.729138, 38.1301, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7177087B2/example-1")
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
