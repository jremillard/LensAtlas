"""US10409036B2/embodiment-3: miniature camera lens, 6 elements, 4.219 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.219 / 2.2
HALF_FIELD = 42.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.704, 0.6, (1.5439, 55.95)),
    (4.031, 0.12, None),
    (4.725, 0.161, (2.1019, 16.79)),
    (3.456, 0.374, None),  # 5
    (-52.998, 0.715, (1.5439, 55.95)),
    (-3.751, 0.175, None),
    (-3.738, 0.257, (1.6355, 23.97)),
    (-7.529, 0.335, None),
    (2.264, 0.597, (1.5352, 56.12)),  # 10
    (108.338, 0.965, None),
    (-1.453, 0.194, (1.713, 53.87)),
    (-11.968, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.135, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.042942, 1.813e-02, -1.6708e-02, 1.8636e-02, 3.7672e-02, -2.1721e-02, -2.5502e-02, 2.2839e-02),
    3: (14.521, -8.1945e-02, 6.2701e-02, -7.3991e-04, 4.6633e-03, 2.9735e-03, -1.9709e-02, 1.5387e-03),
    4: (18.667, -1.1435e-01, 1.2966e-01, -4.9298e-02, -3.0479e-03, -4.1928e-04, -8.4329e-03, -1.0818e-02),
    5: (5.8581, -6.6401e-02, 1.1722e-01, -2.9264e-02, -9.2094e-04, -4.0733e-02, 4.147e-02, -1.5874e-02),
    6: (0.0, -6.468e-02, 1.324e-02, -2.3861e-02, -2.0912e-02, 2.2556e-02, -2.4935e-02, 1.7816e-02),
    7: (1.0711, -6.617e-02, -8.8442e-03, -3.9047e-03, 1.0895e-03, -1.2349e-02, 1.0665e-02, -3.2973e-03),
    8: (-30.693, -1.2141e-01, 7.353e-02, -1.3347e-02, -3.2922e-04, 2.3984e-03, -1.2581e-03, 1.8574e-04),
    9: (1.0325, -1.255e-01, 6.0262e-02, -7.6716e-04, -1.94e-03, -2.8593e-04, 1.0439e-04, -3.7847e-06),
    10: (-4.4381, -4.7699e-02, 5.4382e-03, -2.751e-03, -8.2031e-04, 6.8757e-04, -1.8221e-04, 1.4671e-05),
    11: (980.41, 4.1269e-02, -3.2175e-02, 8.9371e-03, -1.5543e-03, 1.7945e-04, -1.564e-05, 8.4203e-07),
    12: (-1.4612, 1.957e-02, -1.5757e-02, 5.8461e-03, -9.8363e-04, 9.0744e-05, -4.156e-06, 4.8157e-08),
    13: (5.5276, 6.8322e-03, -8.0286e-03, 2.6821e-03, -5.0925e-04, 5.2774e-05, -2.6832e-06, 5.3831e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10409036B2/embodiment-3")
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
