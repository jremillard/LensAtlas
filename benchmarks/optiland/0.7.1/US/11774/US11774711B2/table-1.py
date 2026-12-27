"""US11774711B2/table-1: wide-angle lens, 5 elements, 2.637 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.637 / 2.28
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.028, None),  # 1: stop
    (3.319, 0.523, (1.5444, 55.82)),
    (-7.082, 0.343, None),
    (3.466, 0.241, (1.67, 19.39)),
    (3.405, 0.208, None),  # 5
    (-1.862, 0.719, (1.5346, 55.69)),
    (-0.905, 0.03, None),
    (1.496, 0.31, (1.67, 19.39)),
    (0.932, 0.276, None),
    (1.11, 0.32, (1.5346, 55.69)),  # 10
    (0.827, 0.376, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.436, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (17.69, -2.3981e-01, 2.427e+00, -4.3756e+01, 4.4073e+02, -2.7584e+03, 1.0785e+04, -2.5592e+04, 3.3659e+04, -1.8799e+04),
    3: (-71.702, -2.9901e-01, 1.4373e+00, -2.0542e+01, 1.8033e+02, -1.005e+03, 3.5501e+03, -7.6542e+03, 9.1513e+03, -4.6337e+03),
    4: (11.536, -3.83e-01, 5.7224e-01, -6.1942e+00, 3.0818e+01, -9.4419e+01, 1.8178e+02, -2.082e+02, 1.2885e+02, -3.3124e+01),
    5: (7.5668, -2.2579e-01, 4.7847e-01, -3.4768e+00, 1.2451e+01, -2.7452e+01, 3.905e+01, -3.3944e+01, 1.6165e+01, -3.2152e+00),
    6: (-0.76818, 5.1665e-02, 3.1741e-01, -1.4649e+00, 4.7991e+00, -1.1615e+01, 1.937e+01, -1.9452e+01, 1.0411e+01, -2.283e+00),
    7: (-0.69155, -1.1922e-01, 1.6228e+00, -7.0139e+00, 1.8616e+01, -3.1712e+01, 3.4589e+01, -2.3197e+01, 8.7127e+00, -1.4022e+00),
    8: (-22.893, 2.2731e-01, -1.0537e+00, 2.1766e+00, -2.8846e+00, 2.4306e+00, -1.2861e+00, 4.1125e-01, -7.2252e-02, 5.3359e-03),
    9: (-3.0541, -3.1517e-01, 3.7854e-01, -3.3657e-01, 1.6002e-01, -2.5472e-02, -9.3159e-03, 5.063e-03, -8.7525e-04, 5.4021e-05),
    10: (-1.3085, -6.6312e-01, 7.6422e-01, -7.8228e-01, 5.6117e-01, -2.5638e-01, 7.2852e-02, -1.2453e-02, 1.1718e-03, -4.6658e-05),
    11: (-3.9576, -2.6624e-01, 3.002e-01, -2.9111e-01, 1.9027e-01, -7.8242e-02, 1.9959e-02, -3.0663e-03, 2.5979e-04, -9.3187e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11774711B2/table-1")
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
