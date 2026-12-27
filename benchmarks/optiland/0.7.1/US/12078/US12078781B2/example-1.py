"""US12078781B2/example-1: camera lens, 9 elements, 30.85 mm, f/3.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 30.85 / 3.51

ROWS = [  # radius, thickness, (index, Abbe number)
    (-49.89, 1.84, (1.88202, 37.22)),  # 1
    (15.0845, 2.75, None),
    (17.5672, 2.87, (1.92286, 18.9)),
    (-65.641, 3.84, None),
    (INF, 4.2, None),  # 5: stop
    (-13.1524, 1.44, (1.9515, 29.83)),
    (-16.3514, 0.87, None),
    (-44.8434, 1.0, (1.95906, 17.47)),
    (26.2592, 6.14, (1.497, 81.54)),
    (-12.4075, 0.1, None),  # 10
    (523.8062, 4.63, (1.7725, 49.6)),
    (-15.0, 1.5, None),
    (35.0371, 0.7, (2.001, 29.13)),
    (15.2214, 12.24, None),
    (49.4355, 5.1, (2.1042, 17.02)),  # 15
    (-20.0772, 1.11, (2.0509, 26.94)),
    (32.4055, 21.81, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 0.000497, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.8700186e-04, -1.2524039e-05, 2.2144266e-07, -1.6569463e-09, -2.9686322e-11, 8.0926214e-13, -5.4871611e-15),
    2: (0.0, 4.956697e-04, -1.0689265e-05, 6.2146808e-08, 2.9213132e-09, -4.5072031e-11, -1.1534979e-12, 2.4153504e-14),
    6: (0.0, 3.4285346e-04, -7.5942044e-07, -8.4110416e-09, -2.4656423e-09, 2.5392972e-11, 1.3130562e-13, -5.3654e-16),
    7: (0.0, 5.0356942e-04, 8.3054269e-07, 1.139332e-08, -2.1888758e-09, 1.8267956e-11, 1.4751413e-13, -8.6852042e-19),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12078781B2/example-1")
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
