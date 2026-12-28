"""US6104542A/embodiment-1: eyepiece, 5 elements, 25 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 25 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    7: (0.0, 7.6325e-07, -1.6586e-09, -1.7018e-12, 3.5023e-14),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (257.17, 4.2, (1.79668, 45.4)),  # 1: stop
    (-35.73, 6.1, None),
    (-20.07, 4.3, (1.80518, 25.3)),
    (70.81, 4.9, (1.5168, 64.1)),
    (-32.81, 0.2, None),  # 5
    (80.51, 4.2, (1.713, 53.9)),
    (-47.07, 0.2, None),
    (37.08, 5.5, (1.7481, 52.3)),
    (616.07, 18.4819, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6104542A/embodiment-1")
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
