"""US11209625B2/embodiment-1: miniature camera lens, 6 elements, 3.323 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.323 / 2.15
HALF_FIELD = 44.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (2.108, 0.384, (1.5445, 55.99)),
    (24.325, 0.113, None),
    (-25.67, 0.283, (1.5445, 55.99)),
    (-31.801, 0.112, None),  # 5
    (10.467, 0.249, (1.6613, 20.37)),
    (6.275, 0.317, None),
    (-3.822, 0.385, (1.5352, 56.09)),
    (-1.944, 0.271, None),
    (-0.787, 0.236, (1.6713, 19.24)),  # 10
    (-1.072, 0.049, None),
    (1.095, 0.868, (1.5352, 56.09)),
    (1.046, 1.022, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.2268, -6.2135e-02, -9.9155e-02, 2.9263e-01, -5.2343e-01, -4.9169e-01, 2.195e+00, -1.6923e+00),
    3: (-55.922, -6.74e-02, 3.9919e-02, -4.4792e-02, -9.9695e-02, -2.6571e-01, 1.2579e+00, -1.3602e+00),
    4: (990.81, -3.2493e-03, 4.1162e-02, 6.5509e-02, -3.1583e-01, -6.8657e-01, 2.5209e+00, -2.471e+00),
    5: (-109.97, -6.4722e-02, -7.3768e-02, -5.0896e-02, 2.2418e-02, -1.8967e-01, 3e-01, -2.833e-01),
    6: (118.59, -1.595e-01, -1.3573e-01, -8.6929e-02, 1.6662e-01, 1.7239e-01, -4.9742e-02, -1.0406e-01),
    7: (-1.5977, -5.5539e-02, -9.3197e-02, -1.253e-02, 7.4713e-02, 3.5564e-02, -5.0846e-02, 2.1522e-02),
    8: (-6.4092, -1.1016e-01, 2.747e-02, -9.2149e-03, -4.7411e-02, -2.3578e-02, 7.7276e-02, -1.5332e-02),
    9: (1.4373, -1.0848e-01, 5.3738e-02, 1.6952e-02, 4.9251e-03, 1.2287e-02, 7.9236e-03, -1.7828e-03),
    10: (-5.7654, -1.1559e-02, 3.9053e-03, 1.1519e-02, -1.085e-03, -3.7009e-03, -1.8479e-03, 1.0928e-03),
    11: (-4.0925, 5.0996e-02, -1.3955e-02, -8.3209e-04, 5.0822e-04, 2.8156e-04, 1.5252e-05, -6.0156e-05),
    12: (-8.1848, -6.8953e-02, 1.0656e-02, 1.1133e-04, -4.4858e-05, -5.5942e-06, -2.0421e-06, 3.1272e-07),
    13: (-4.6868, -3.7693e-02, 7.0893e-03, -9.3967e-04, 5.0141e-05, -6.151e-07, -5.7937e-08, 4.5263e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209625B2/embodiment-1")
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
