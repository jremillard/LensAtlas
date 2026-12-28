"""US5726808A/embodiment-1: eyepiece, 5 elements, 18.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 18.3 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (0.1, 9.6e-07, 1.4e-09, 0.0, -1.3e-13),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (-52.7, 4.0, (1.713, 53.9)),  # 1: stop
    (-18, 0.2, None),
    (225.7, 2.0, (1.805, 25.5)),
    (40.2, 6.0, (1.62, 60.4)),
    (-27.6, 0.2, None),  # 5
    (26.7, 10.5, (1.62, 60.4)),
    (-38.9, 2.0, (1.805, 25.5)),
    (30.3, 6.8912, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5726808A/embodiment-1")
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
