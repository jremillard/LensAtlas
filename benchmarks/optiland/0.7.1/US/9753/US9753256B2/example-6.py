"""US9753256B2/example-6: camera lens, 6 elements, 9.78 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 9.78 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.6851, 1.3, (1.5891, 61.1)),  # 1
    (5.1383, 1.73981, None),
    (16.029, 2.5, (1.5176, 63.5)),
    (-16.8086, 0.1, None),
    (6.403, 2.65, (1.883, 40.8)),  # 5
    (19.0103, 0.9879, None),
    (INF, 0.30064, None),  # 7: stop
    (-61.1494, 0.70002, (1.9228, 18.9)),
    (5.4621, 0.91828, None),
    (-12.1786, 2.45658, (1.883, 40.8)),  # 10
    (-6.8772, 0.1, None),
    (8.2431, 2.30002, (1.618, 63.3)),
    (-100.0, 5.0, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.30544, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    3: (-1.0, -1.2122297e-03, 1.3696011e-03, -7.1383552e-04, 2.4890633e-04, -4.0674983e-05, -1.3564392e-05, 7.7003547e-06, -1.0465075e-06),
    4: (-1.0, -8.0487055e-04, 8.1164445e-04, -6.8390789e-04, 1.6003414e-04, -9.3041614e-06, -5.0412821e-06, 1.5575402e-06, -2.468452e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753256B2/example-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
