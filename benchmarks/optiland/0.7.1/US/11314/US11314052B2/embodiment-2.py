"""US11314052B2/embodiment-2: miniature camera lens, 6 elements, 3.772 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.772 / 2.1
HALF_FIELD = 40.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.03, None),  # 1: stop
    (11.07, 0.205, (1.5449, 55.93)),
    (18.357, 0.03, None),
    (1.717, 0.659, (1.5449, 55.93)),
    (-31.024, 0.04, None),  # 5
    (-88.163, 0.22, (1.651, 21.51)),
    (3.47, 0.325, None),
    (4.156, 0.242, (1.651, 21.51)),
    (5.454, 0.426, None),
    (-4.061, 0.597, (1.5449, 55.93)),  # 10
    (-1.172, 0.504, None),
    (-4.004, 0.308, (1.5449, 55.93)),
    (1.657, 0.735, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -4.264e-02, 1.0766e-01, -5.6949e-02, 8.5429e-04, 2.696e-02, -1.4755e-02, 9.1346e-04),
    3: (0.0, 9.9834e-03, 6.8271e-02, 3.5414e-02, -5.3663e-02, -2.0905e-03, 2.2684e-02, -3.177e-04),
    4: (-0.16716, 4.0701e-02, -2.9471e-02, 3.0271e-02, -3.2432e-02, -2.4972e-02, 4.0005e-02, -4.612e-02),
    5: (0.0, -1.2028e-01, 1.3e-01, -1.8437e-01, 2.2841e-02, 5.5094e-02, -2.7251e-04, -2.4024e-02),
    6: (-100.0, -6.1587e-02, 2.0814e-01, -2.0756e-01, -2.5431e-02, 6.2286e-02, 1.2932e-01, -7.721e-02),
    7: (-0.71696, 3.5005e-02, 6.801e-02, 6.4795e-02, -6.6561e-02, -1.8421e-01, 2.7222e-01, -3.1351e-02),
    8: (-0.86976, -1.2965e-01, 3.2528e-02, 2.2345e-02, -2.9895e-02, 9.8886e-03, 2.4395e-02, -2.5783e-02),
    9: (-1.2753, -1.0607e-01, 2.7223e-02, -2.6578e-02, 2.7844e-02, 2.3808e-03, -5.6733e-04, -2.9365e-03),
    10: (7.004, 1.1127e-02, -2.4061e-02, 3.9945e-02, -4.4457e-02, 1.8215e-02, -6.4751e-04, -2.9972e-04),
    11: (-3.7409, -4.7135e-02, 2.9905e-02, 1.4138e-02, -1.2243e-02, 1.745e-03, 2.868e-04, -8.8411e-05),
    12: (-35.204, -9.6468e-02, 4.1015e-02, -7.6336e-03, 6.5661e-04, -1.1845e-05, -3.5771e-06, 3.8503e-07),
    13: (-10.198, -6.6874e-02, 2.4406e-02, -6.4196e-03, 8.5022e-04, -1.9705e-05, -8.0752e-06, 6.6237e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314052B2/embodiment-2")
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
