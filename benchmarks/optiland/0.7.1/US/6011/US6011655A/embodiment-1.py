"""US6011655A/embodiment-1: eyepiece, 4 elements, 15.06 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 15.06 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4
    2: (-1.0, 2.6581e-05),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.25, 5.92, (1.49175, 57.4)),  # 1: stop
    (-11.117, 0.91, None),
    (-10.503, 1.5, (1.58547, 29.9)),
    (26.766, 0.4, None),
    (29.109, 6.1, (1.49176, 57.4)),  # 5
    (-15.25, 0.5, None),
    (22.838, 3.5, (1.60311, 60.7)),
    (-43.779, 9.7049, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6011655A/embodiment-1")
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
