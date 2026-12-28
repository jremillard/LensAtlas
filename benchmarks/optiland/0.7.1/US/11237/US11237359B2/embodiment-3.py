"""US11237359B2/embodiment-3: wide-angle lens, 6 elements, 3.216 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.216 / 2
HALF_FIELD = 45.095

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.921, 0.22, (1.5445, 55.99)),
    (2.223, 0.035, None),
    (2.358, 0.407, (1.5445, 55.99)),
    (10.864, 0.191, None),  # 5
    (4.485, 0.23, (1.6613, 20.37)),
    (4.497, 0.313, None),
    (-3.888, 0.429, (1.5352, 56.09)),
    (-1.905, 0.202, None),
    (-0.759, 0.286, (1.6713, 19.24)),  # 10
    (-1.192, 0.039, None),
    (1.018, 0.888, (1.5352, 56.09)),
    (1.096, 0.946, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.56549, -6.2749e-02, 5.7227e-02, -2.1755e-01, 6.7911e-02, 1.5008e-01, -9.3811e-03, -1.714e-01),
    3: (2.0385, -1.0435e-03, 2.5061e-02, -3.1534e-01, -1.137e-01, 4.1172e-01, 3.9929e-01, -6.4991e-01),
    4: (0.80215, 4.7716e-02, 2.0582e-02, -2.156e-01, -1.186e-01, 1.834e-01, 3.4084e-01, -2.9974e-01),
    5: (0.0, -1.1531e-01, 4.4163e-02, -2.4354e-01, 8.8294e-02, 1.5984e-01, -1.9582e-01, 1.9822e-01),
    6: (-12.4, -1.2678e-01, -5.2546e-02, -1.4956e-01, -2.8228e-02, 1.7841e-01, 3.4523e-01, -2.7881e-01),
    7: (6.0125, -4.4011e-02, -9.5683e-02, -8.0157e-03, 6.2072e-02, 2.8491e-02, -1.9912e-02, -1.042e-02),
    8: (0.0, -1.3053e-01, 2.2191e-02, 1.3246e-02, -1.8613e-02, 1.6046e-02, 1.0514e-01, -9.4981e-02),
    9: (1.4436, -1.3841e-01, 4.8029e-02, 2.3393e-02, 5.8458e-03, 1.1086e-02, 6.6187e-03, 2.5035e-03),
    10: (-5.7291, -2.4734e-02, -6.6046e-03, 4.8423e-03, -5.6706e-04, -3.9309e-03, -1.8909e-03, -3.1375e-04),
    11: (-4.9271, 4.0231e-02, -1.8561e-02, -1.5285e-03, 1.9107e-04, 2.0843e-04, 8.7551e-05, -6.0264e-06),
    12: (-6.9338, -7.4716e-02, 1.106e-02, 1.2244e-04, -4.7911e-05, -5.1424e-06, -1.9705e-06, 3.2508e-07),
    13: (-4.339, -3.9656e-02, 6.8251e-03, -9.4904e-04, 5.3614e-05, -4.5068e-07, -6.9193e-08, 4.6268e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11237359B2/embodiment-3")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
