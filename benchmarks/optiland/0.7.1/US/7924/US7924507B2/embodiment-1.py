"""US7924507B2/embodiment-1: eyepiece, 3 elements, 66.08 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 66.08 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6
    1: (-0.3766, 0.0, -1.3031e-07),
    3: (-2.9588, 0.0, 0.0),
    4: (-1.3535, 0.0, 5.2897e-10),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (-20.1434, 2.0, (1.49108, 57.57)),  # 1: stop
    (86.644, 9.7, None),
    (24.0409, 6.8, (1.5247, 56.24)),
    (-16.7555, 0.6, None),
    (-41.2059, 2.0, (1.58276, 30.34)),  # 5
    (109.9112, 84.5669, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7924507B2/embodiment-1")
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
