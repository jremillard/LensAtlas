"""US11693218B2/embodiment-3: miniature camera lens, 8 elements, 5.92 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.92 / 2.48
HALF_FIELD = 24.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.453, None),  # 1: stop
    (1.779, 0.653, (1.5444, 55.82)),
    (-10.346, 0.049, None),
    (-10.154, 0.25, (1.67, 19.39)),
    (26.566, 0.051, None),  # 5
    (7.299, 0.23, (1.6153, 25.94)),
    (3.637, 0.033, None),
    (3.428, 0.23, (1.67, 19.39)),
    (2.41, 0.365, None),
    (-2.92, 0.232, (1.5444, 55.82)),  # 10
    (-5.135, 0.03, None),
    (3.472, 0.507, (1.67, 19.39)),
    (45.432, 1.061, None),
    (-4.579, 0.699, (1.67, 19.39)),
    (16.349, 0.219, None),  # 15
    (-6.11, 0.536, (1.5444, 55.82)),
    (-6.755, 0.2, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.442, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.0096177, 2.9687e-03, -2.2295e-03, 1.7588e-02, -5.434e-02, 1.0589e-01, -1.2819e-01, 9.3734e-02, -3.8237e-02, 6.7156e-03),
    3: (42.934, 4.6433e-02, -1.0981e-01, 3.1424e-01, -5.5873e-01, 6.2629e-01, -4.4463e-01, 1.9249e-01, -4.5163e-02, 4.1948e-03),
    4: (-66.851, 4.3533e-02, -1.5612e-01, 4.959e-01, -9.6895e-01, 1.2274e+00, -1.0176e+00, 5.3215e-01, -1.5821e-01, 2.004e-02),
    5: (-200.0, 3.3667e-02, -1.0693e-01, 1.6261e-01, 1.4964e-01, -8.6887e-01, 1.4491e+00, -1.3287e+00, 6.6284e-01, -1.3849e-01),
    6: (-184.66, 2.612e-02, -5.164e-02, -4.3397e-01, 1.9921e+00, -4.0635e+00, 4.9547e+00, -3.7841e+00, 1.6844e+00, -3.2927e-01),
    7: (-107.72, 4.8706e-02, -8.8803e-02, -4.6204e-01, 1.2595e+00, -2.6114e-02, -3.4543e+00, 5.0918e+00, -3.122e+00, 7.4783e-01),
    8: (-84.769, 2.0855e-02, 8.8411e-03, -4.4292e-01, 9.8155e-01, 3.8653e-01, -3.6765e+00, 5.0599e+00, -3.0933e+00, 7.6015e-01),
    9: (-3.1935, -5.2148e-02, 1.5184e-01, -3.4618e-01, 7.7783e-01, -9.3046e-01, 5.343e-01, 7.9784e-02, -3.3155e-01, 1.3042e-01),
    10: (5.3462, 1.3174e-01, -2.1945e-01, 2.8156e-01, -3.4143e-01, 2.7948e-01, 5.0403e-01, -1.6226e+00, 1.6566e+00, -6.4159e-01),
    11: (-5.6386, 7.5772e-02, -2.6526e-02, -1.0252e-01, 7.3607e-02, 4.2364e-01, -1.1736e+00, 1.3174e+00, -7.3599e-01, 1.6862e-01),
    12: (-3.2315, -4.2048e-02, 1.7145e-01, -3.0186e-01, 5.1016e-01, -6.2363e-01, 5.0954e-01, -2.6241e-01, 7.6992e-02, -9.7162e-03),
    13: (-180.17, -4.0321e-02, 5.709e-02, 1.4779e-02, -9.9665e-02, 2.382e-01, -3.0055e-01, 2.2666e-01, -9.5839e-02, 1.7738e-02),
    14: (7.1026, -1.0205e-01, 2.224e-03, -8.1715e-03, 6.5962e-02, -1.3189e-01, 1.2892e-01, -6.7611e-02, 1.7846e-02, -1.7504e-03),
    15: (-75.811, -2.7698e-02, -9.0162e-02, 1.3553e-01, -9.6261e-02, 4.0534e-02, -1.0567e-02, 1.6711e-03, -1.465e-04, 5.4438e-06),
    16: (-5.6274, 6.7515e-02, -2.1813e-01, 2.4744e-01, -1.5015e-01, 5.3847e-02, -1.1633e-02, 1.4445e-03, -8.8717e-05, 1.7e-06),
    17: (-76.804, 5.1997e-03, -9.6606e-02, 1.0743e-01, -6.8872e-02, 2.9053e-02, -8.2786e-03, 1.5306e-03, -1.6517e-04, 7.8758e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11693218B2/embodiment-3")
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
