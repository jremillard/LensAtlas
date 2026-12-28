"""US11209622B2/embodiment-1: miniature camera lens, 6 elements, 3.915 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.915 / 2
HALF_FIELD = 39.545

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.08, None),  # 1: stop
    (2.194, 0.22, (1.6713, 19.24)),
    (2.445, 0.03, None),
    (3.38, 0.661, (1.5449, 55.93)),
    (-4.374, 0.189, None),  # 5
    (70.065, 0.22, (1.6713, 19.24)),
    (3.122, 0.39, None),
    (3.753, 0.376, (1.651, 21.51)),
    (5.237, 0.439, None),
    (-26.978, 0.562, (1.5449, 55.93)),  # 10
    (-1.332, 0.399, None),
    (-4.705, 0.4, (1.5449, 55.93)),
    (1.596, 0.789, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.7448, -2.6723e-02, -3.4628e-02, 1.5026e-03, -1.1407e-02, -6.2987e-03, 2.9286e-02, -1.3912e-02),
    3: (-3.6488, -3.2785e-02, -1.1534e-02, -3.53e-03, -1.3706e-03, 4.2785e-03, 3.1994e-03, -3.0184e-03),
    4: (0.32128, -6.5717e-03, 2.7435e-02, -2.4626e-03, -5.0912e-04, -5.3996e-03, -3.3292e-03, 2.5007e-03),
    5: (-0.21989, 3.1799e-03, -2.6165e-02, 6.9361e-03, 8.1343e-04, -8.2821e-04, -8.9568e-04, 4.069e-04),
    6: (0.0, -3.9652e-02, -4.8667e-03, 8.3154e-03, 6.1447e-03, 1.5435e-03, -4.6253e-04, -3.1205e-04),
    7: (-10.281, -9.1283e-03, 2.7142e-03, 1.0525e-02, 2.0051e-04, -4.9481e-04, 4.1269e-04, 5.9578e-04),
    8: (0.0, -4.1627e-02, 8.2175e-03, 5.3546e-04, -3.905e-04, -1.4011e-04, -2.0646e-05, 5.6905e-06),
    9: (0.0, -4.8708e-02, 1.2053e-03, 9.1561e-04, 2.1338e-04, -4.6819e-05, -1.0932e-05, 5.8782e-06),
    10: (0.0, -3.0811e-02, -4.6146e-03, -1.0434e-03, -5.3731e-04, -2.9108e-05, 3.793e-05, 3.0076e-05),
    11: (-4.0493, -2.2001e-02, 8.9862e-03, 9.4636e-04, -8.1094e-05, -2.3126e-05, -6.5038e-06, -7.3933e-07),
    12: (0.0, -1.7699e-02, 2.4586e-03, 1.9932e-04, 1.9256e-05, -4.772e-07, -4.1032e-07, -7.0829e-08),
    13: (-9.0955, -2.4942e-02, 2.6463e-03, -2.6961e-04, -4.1365e-06, 7.261e-07, 7.7563e-08, -4.1554e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209622B2/embodiment-1")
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
