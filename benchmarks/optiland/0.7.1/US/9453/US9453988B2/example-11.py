"""US9453988B2/example-11: camera lens, 6 elements, 4.74 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.74 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.0391, 0.9, (1.755, 52.3)),  # 1
    (3.6694, 3.64233, None),
    (8.1091, 2.5, (1.8208, 42.7)),
    (-8.742, 0.25, None),
    (INF, 0.99982, None),  # 5: stop
    (-5.0354, 0.8, (1.6336, 23.6)),
    (15.3194, 0.48, None),
    (10.8015, 2.2, (1.53114, 55.4)),
    (-4.2249, 0.22, None),
    (16.3997, 2.50006, (1.53114, 55.4)),  # 10
    (-4.8924, 0.6, None),
    (-4.5756, 0.8, (1.6336, 23.6)),
    (INF, 0.1, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 3.07284, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, -2.7025319e-04, 4.5732506e-05, 1.0233093e-05, -5.5613762e-07, -9.3846047e-07, -2.6518652e-07, 2.8230855e-08, 8.223413e-08),
    7: (-1.0, -2.2400561e-04, 2.1549486e-03, -3.3231863e-03, 3.4611213e-03, -1.366555e-03, 9.7590836e-05, 7.7273291e-05, -1.4400348e-05),
    8: (0.0, 1.7287109e-04, 2.9809328e-05, 6.1412992e-06, 1.7054721e-06, 6.0205957e-07, 2.2812878e-07, 8.3937261e-08, 2.6945473e-08),
    9: (0.0, 0.0, 1.6242595e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, -4.6940721e-04, 1.9593801e-04, -2.1283444e-03, 9.4854193e-04, -2.4922676e-04, 1.8086987e-05, 0.0, 0.0),
    12: (-1.0, -1.0583237e-02, 1.4889178e-02, -9.111591e-03, 3.2282397e-03, -5.9394923e-04, 4.1756415e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9453988B2/example-11")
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
