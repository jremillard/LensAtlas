"""US7969658B2/example-1: eyepiece, 3 elements, 24.916 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 24.916 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6, A8
    3: (-11.1683, 4.9071e-05, 1.8056e-06, -1.9065e-08),
    5: (-0.5995, -0.00015483, -5.2824e-06, -1.3779e-08),
    7: (-8.6058, -2.8539e-05, 3.9365e-07, 4.452e-10),
    8: (-1.8699, -0.00012667, 2.3649e-07, 5.2496e-09),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 1.2, (1.51633, 64.14)),  # 1: stop
    (INF, 3.2188, None),
    (-25.2482, 2.5, (1.52542, 55.78)),
    (-16.7195, 11.36153, None),
    (-5.8301, 1.8, (1.58423, 30.49)),  # 5
    (-21.052, 0.767, None),
    (20.0277, 5.5, (1.52542, 55.78)),
    (-9.1323, 0.7139, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 26.4537, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7969658B2/example-1")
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
