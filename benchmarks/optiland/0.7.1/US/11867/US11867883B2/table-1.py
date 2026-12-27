"""US11867883B2/table-1: miniature camera lens, 6 elements, 3.715 mm, f/2.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.715 / 2.31
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.31, 0.454, (1.5444, 55.82)),
    (4.852, 0.118, None),
    (49.636, 0.214, (1.67, 19.39)),
    (4.427, 0.179, None),  # 5
    (10.257, 0.241, (1.5444, 55.82)),
    (7.667, 0.147, None),
    (3.328, 0.23, (1.6153, 25.94)),
    (4.048, 0.486, None),
    (6.824, 0.361, (1.5444, 55.82)),  # 10
    (-3.404, 0.539, None),
    (29.375, 0.35, (1.5346, 55.69)),
    (1.352, 0.2, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.519, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.59619, 4.2137e-02, -1.3221e-03, 2.5597e-01, -1.4891e+00, 5.807e+00, -1.3816e+01, 1.9573e+01, -1.5167e+01, 5.0841e+00),
    3: (27.639, -9.7133e-02, -2.2484e-02, 5.4513e-01, -4.4872e+00, 2.1232e+01, -5.8697e+01, 9.3178e+01, -7.7927e+01, 2.6869e+01),
    4: (99.5, -1.0548e-01, 5.2655e-03, 1.4793e+00, -8.8806e+00, 3.4213e+01, -8.4145e+01, 1.2516e+02, -1.0029e+02, 3.2801e+01),
    5: (-8.7297, -4.5531e-02, 4.7396e-01, -3.4602e+00, 2.1774e+01, -8.672e+01, 2.2011e+02, -3.4628e+02, 3.0937e+02, -1.1919e+02),
    6: (61.462, -1.7006e-01, 9.4067e-01, -8.2894e+00, 4.2323e+01, -1.4951e+02, 3.5285e+02, -5.2873e+02, 4.5283e+02, -1.6618e+02),
    7: (17.251, -4.1544e-01, 1.9036e+00, -8.5877e+00, 2.6132e+01, -5.7873e+01, 8.9275e+01, -9.1345e+01, 5.641e+01, -1.5638e+01),
    8: (8.7515, -7.6016e-01, 1.7911e+00, -4.5088e+00, 8.7667e+00, -1.3408e+01, 1.5331e+01, -1.327e+01, 8.4439e+00, -2.7934e+00),
    9: (6.0309, -5.9624e-01, 1.0067e+00, -1.6768e+00, 1.7261e+00, -7.6761e-02, -2.691e+00, 3.9343e+00, -2.4338e+00, 5.6793e-01),
    10: (-43.801, -1.0676e-01, -1.1524e-01, 5.2653e-01, -1.1259e+00, 1.3818e+00, -1.1276e+00, 5.7058e-01, -1.532e-01, 1.6294e-02),
    11: (-3.9751, -3.889e-02, -1.7291e-02, 1.5514e-01, -1.2285e-01, -8.5929e-02, 1.5431e-01, -7.8908e-02, 1.7884e-02, -1.5437e-03),
    12: (-82.109, -6.0106e-01, 6.7746e-01, -4.3588e-01, 1.8042e-01, -4.9e-02, 8.6804e-03, -9.6727e-04, 6.1629e-05, -1.7135e-06),
    13: (-10.555, -2.4448e-01, 2.2173e-01, -1.2812e-01, 4.7635e-02, -1.1491e-02, 1.753e-03, -1.59e-04, 7.537e-06, -1.3322e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11867883B2/table-1")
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
