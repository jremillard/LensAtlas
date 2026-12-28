"""US6529335B2/example-1: eyepiece, 4 elements, 14 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 14 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (-1.0, -0.000167, 1.63e-06, 0.0, -3.82e-11),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (-120, 0.1, (1.552, 38.5)),  # 1: stop
    (-60, 1.5, (1.805, 25.4)),
    (14.9, 8.5, (1.589, 61.1)),
    (-14.9, 0.2, None),
    (16.5, 5.2, (1.589, 61.1)),  # 5
    (-56.7, 13.0041, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6529335B2/example-1")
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
