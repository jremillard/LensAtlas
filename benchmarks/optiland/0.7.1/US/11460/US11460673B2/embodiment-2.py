"""US11460673B2/embodiment-2: miniature camera lens, 7 elements, 4.25 mm, f/1.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.25 / 1.66
HALF_FIELD = 38.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.287, None),  # 1: stop
    (2.485, 0.519, (1.5441, 55.93)),
    (-30.991, 0.037, None),
    (4.892, 0.272, (1.5661, 37.71)),
    (2.116, 0.115, None),  # 5
    (1.864, 0.228, (1.6713, 19.24)),
    (1.638, 0.204, None),
    (3.156, 1.041, (1.5441, 55.93)),
    (-14.038, 0.252, None),
    (-1.642, 0.27, (1.6713, 19.24)),  # 10
    (-2.174, 0.06, None),
    (2.228, 0.433, (1.5441, 55.93)),
    (4.531, 0.673, None),
    (9.355, 0.518, (1.5441, 55.93)),
    (1.782, 0.4, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.167, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.2428, -2.2353e-02, 1.2812e-02, -3.5623e-02, 3.0051e-02, -8.9703e-03, 9.041e-04, 1.5804e-04, 0.0, 0.0),
    3: (-50.0, -5.7788e-03, -2.9197e-02, 5.9883e-02, -3.2534e-02, 8.5895e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-9.7963, 4.0182e-02, -9.2911e-02, 1.1124e-01, -3.9428e-02, 4.3638e-04, 0.0, 0.0, 0.0, 0.0),
    5: (-5.2445, -1.5268e-02, 3.6577e-01, -1.3701e+00, 2.2809e+00, -2.2179e+00, 1.2757e+00, -4.0059e-01, 5.2776e-02, 0.0),
    6: (-7.5934, -9.76e-02, 4.3123e-01, -1.0075e+00, 1.1764e+00, -8.6447e-01, 4.342e-01, -1.3456e-01, 1.8755e-02, 0.0),
    7: (-0.11913, -2.6275e-01, 4.517e-01, -7.0647e-01, 6.1248e-01, -2.6091e-01, 4.4799e-02, 0.0, 0.0, 0.0),
    8: (-0.60172, -6.7864e-02, 1.3085e-01, -2.4628e-01, 3.9785e-01, -4.8494e-01, 4.0491e-01, -2.1491e-01, 6.4758e-02, -8.4296e-03),
    9: (-50.0, -5.3792e-03, -1.9964e-02, 1.9191e-03, -4.6808e-03, 1.9135e-02, -1.172e-02, 1.0566e-03, 8.721e-04, -1.9516e-04),
    10: (-1.4823, 2.4064e-01, -3.6008e-01, 2.7233e-01, -9.1789e-02, 7.2148e-03, 3.5504e-03, -7.7564e-04, 0.0, 0.0),
    11: (-7.3034, 6.8576e-02, -8.324e-02, -1.1076e-01, 2.9061e-01, -2.4673e-01, 1.0892e-01, -2.6198e-02, 3.1293e-03, -1.3318e-04),
    12: (-0.020993, -1.6813e-01, 2.6035e-01, -4.5358e-01, 4.6654e-01, -3.0698e-01, 1.3071e-01, -3.4823e-02, 5.2424e-03, -3.3714e-04),
    13: (-9.9023, -1.4054e-01, 2.9405e-01, -4.3257e-01, 3.6168e-01, -1.9217e-01, 6.522e-02, -1.347e-02, 1.53e-03, -7.3062e-05),
    14: (6.8822, -3.0932e-01, 1.7105e-01, -2.8076e-02, -6.6447e-02, 5.6723e-02, -2.0092e-02, 3.6983e-03, -3.4928e-04, 1.3433e-05),
    15: (-0.60587, -2.9721e-01, 1.9537e-01, -9.8862e-02, 3.1592e-02, -6.1533e-03, 6.9842e-04, -4.0613e-05, 6.604e-07, 2.3104e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11460673B2/embodiment-2")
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
