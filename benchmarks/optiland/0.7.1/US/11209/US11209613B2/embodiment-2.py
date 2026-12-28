"""US11209613B2/embodiment-2: miniature camera lens, 6 elements, 3.225 mm, f/2.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.225 / 2.21
HALF_FIELD = 44.845

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.075, None),  # 1: stop
    (1.9, 0.22, (1.5445, 55.99)),
    (2.106, 0.038, None),
    (1.897, 0.416, (1.5445, 55.99)),
    (8.646, 0.18, None),  # 5
    (-4.222, 0.23, (1.6613, 20.37)),
    (-4.115, 0.315, None),
    (-3.506, 0.408, (1.5352, 56.09)),
    (-1.959, 0.185, None),
    (-0.773, 0.294, (1.6713, 19.24)),  # 10
    (-1.238, 0.033, None),
    (1.039, 0.877, (1.5352, 56.09)),
    (1.118, 0.992, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.6301, -3.9561e-02, 2.0255e-01, -1.9222e-01, -1.1972e+00, 2.2096e-01, 8.8811e+00, -1.1219e+01),
    3: (4.7621, 5.8948e-02, 3.0749e-02, -4.9479e-01, -5.368e-04, 2.0836e+00, 5.0261e+00, -1.5927e+01),
    4: (-0.68973, 6.9262e-02, 7.5116e-02, -3.3383e-01, -1.4697e-01, 1.7192e+00, 3.3947e+00, -1.1044e+01),
    5: (-23.551, -1.1008e-01, -7.5129e-02, -3.5004e-01, 4.2891e-01, 4.1909e-01, -2.2965e+00, 3.3382e+00),
    6: (6.3367, -1.4343e-01, -1.0894e-01, -1.1417e-01, 3.1688e-03, 1.8839e-01, 9.0146e-01, 1.0544e+00),
    7: (3.8672, -4.6256e-02, -4.9161e-02, 5.3494e-02, 6.7148e-02, -6.4337e-02, -3.7558e-02, 2.9912e-01),
    8: (-5.7503, -1.1731e-01, 3.0841e-02, 1.5767e-02, -2.4032e-02, 1.2923e-04, 9.1169e-02, -7.3563e-02),
    9: (1.3579, -1.2439e-01, 5.1329e-02, 2.3943e-02, 7.2354e-03, 1.0095e-02, 6.8324e-03, 3.2666e-03),
    10: (-6.0335, -4.1702e-02, -1.0726e-02, 4.7164e-03, -7.9917e-04, -4.9105e-03, -2.3166e-03, -3.1396e-04),
    11: (-5.3986, 4.1979e-02, -1.843e-02, -1.3011e-03, 3.3854e-04, 1.9771e-04, 6.2073e-05, -2.4911e-05),
    12: (-7.2634, -7.4173e-02, 1.1169e-02, 1.2672e-04, -4.6291e-05, -5.2181e-06, -2.0398e-06, 3.311e-07),
    13: (-4.6894, -3.9475e-02, 6.628e-03, -9.4601e-04, 5.4733e-05, -3.7329e-07, -7.2028e-08, 5.4599e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209613B2/embodiment-2")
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
