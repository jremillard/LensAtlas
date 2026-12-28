"""US5162945A/example-1: eyepiece, 3 elements, 1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1 / 4

ASPHERES = {  # surface: conic constant, A4, A6
    3: (5.138, -0.217588, -0.322044),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.901, 0.34, (1.51633, 64.1)),  # 1: stop
    (-1.162, 0.017, None),
    (1.675, 0.531, (1.492, 57.4)),
    (-0.632, 0.169, (1.585, 29.9)),
    (-2.301, 0.4918, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5162945A/example-1")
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
