"""US6809875B2/embodiment-1: eyepiece, 3 elements, 13.33 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 13.33 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (0.0, -0.0043146, 0.0, 0.0, 0.0),
    5: (0.0, 0.00013675, -8.6996e-06, 0.0, 0.0),
    6: (0.0, 2.7486e-05, 1.9162e-06, -1.1915e-07, 1.9133e-09),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (-8.5423, 2.1536, (1.58874, 30.49)),  # 1: stop
    (-13.4846, 0.5259, None),
    (38.485, 3.4437, (1.49445, 57.66)),
    (-7.545, 1.5645, None),
    (203.3223, 18.5223, (1.49445, 57.66)),  # 5
    (-13.2403, 2.1664, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6809875B2/embodiment-1")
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
