"""US9063320B2/embodiment-6: miniature camera lens, 6 elements, 7.55 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.55 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.337, 1.395, (1.544, 56.11)),  # 1
    (-67.701, 0.05, None),
    (INF, 0.15, None),  # 3: stop
    (7.379, 0.58, (1.651, 21.54)),
    (3.29, 0.64, None),  # 5
    (-38.072, 0.55, (1.544, 56.11)),
    (-41.132, 0.043, None),
    (7.079, 0.695, (1.544, 56.11)),
    (10.065, 0.663, None),
    (-18.273, 1.557, (1.531, 55.75)),  # 10
    (-1.841, 0.234, None),
    (-7.205, 0.9, (1.544, 56.11)),
    (2.362, 0.537, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),  # 15
    (INF, 0.5, (1.517, 64.2)),
    (INF, 0.394, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.6654e-04, -3.4471e-05, 4.4125e-05, 2.0032e-06, 0.0, 0.0),
    2: (0.0, -3.9715e-03, 3.7979e-03, -7.503e-04, 4.8554e-05, 0.0, 0.0),
    4: (0.0, -2.407e-02, 1.0138e-02, -2.2174e-03, 1.655e-04, 0.0, 0.0),
    5: (0.0, -2.5347e-02, 8.8856e-03, -1.9425e-03, 1.6922e-04, 0.0, 0.0),
    8: (0.0, -1.2824e-02, 2.6316e-04, 1.9175e-04, -3.2604e-05, 0.0, 0.0),
    9: (0.0, -1.1346e-02, -1.0104e-04, 5.338e-05, -9.1268e-06, 0.0, 0.0),
    10: (0.0, -5.8678e-03, -1.3478e-04, -6.3827e-04, 1.2626e-04, -1.2268e-05, 0.0),
    11: (-5.1027, -1.3262e-02, 1.9447e-03, -3.8884e-04, 3.205e-05, -1.2964e-07, 0.0),
    12: (-86.41, -1.6075e-02, 9.8423e-04, 3.7361e-05, -3.4192e-06, 4.9999e-08, 0.0),
    13: (-8.7169, -1.0201e-02, 1.0842e-03, -1.0755e-04, 6.2678e-06, -2.1409e-07, 3.6374e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9063320B2/embodiment-6")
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
