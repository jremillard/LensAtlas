"""US11215794B2/embodiment-2: miniature camera lens, 6 elements, 3.295 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.295 / 2.3
HALF_FIELD = 44.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.135, None),  # 1: stop
    (1.71, 0.298, (1.5445, 55.99)),
    (1.914, 0.097, None),
    (1.735, 0.371, (1.5445, 55.99)),
    (2.22, 0.194, None),  # 5
    (4.317, 0.244, (1.6613, 20.37)),
    (5.122, 0.153, None),
    (3.34, 0.514, (1.5352, 56.09)),
    (-5.268, 0.264, None),
    (-0.799, 0.299, (1.6713, 19.24)),  # 10
    (-1.329, 0.026, None),
    (1.083, 0.821, (1.5352, 56.09)),
    (1.155, 0.89, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.97008, -9.419e-02, -1.1878e-02, 4.7257e-01, 8.1181e-01, -8.9801e+00, 1.8454e+01, -1.171e+01),
    3: (-24.609, -5.5882e-02, 1.2351e-02, -3.1539e-01, 1.1682e+00, 2.068e+00, -8.7237e+00, 8.3237e+00),
    4: (-15.424, -1.4412e-01, -2.2177e-01, 1.2496e-01, 8.2391e-01, -1.0891e-01, -3.2697e+00, 3.9582e+00),
    5: (0.0, -1.7049e-01, -1.5577e-01, -4.0946e-02, 3.297e-01, -2.8643e-01, -9.4325e-01, 9.2737e-01),
    6: (12.299, -6.2985e-02, -4.889e-02, -2.9399e-02, -2.1289e-03, -1.2075e-01, -2.1646e-01, 1.8055e-01),
    7: (-36.69, -8.2825e-02, -9.0862e-03, 4.2039e-02, -6.5139e-03, -1.1155e-01, -2.3272e-02, 1.0109e-01),
    8: (-0.41877, -1.2825e-01, 3.4953e-02, 5.1933e-03, -4.4192e-02, -1.4946e-02, 8.5144e-02, -5.013e-02),
    9: (0.93401, -1.0426e-01, 4.7737e-02, 1.4318e-02, -2.3719e-03, 2.7776e-03, 4.3871e-04, -3.9105e-03),
    10: (-6.9075, -2.9882e-02, -7.934e-03, 1.0442e-02, 4.8095e-03, -2.0651e-03, -1.2903e-03, -2.5458e-04),
    11: (-12.687, 5.2336e-02, -1.6328e-02, -1.0728e-03, 4.0925e-04, 2.3161e-04, 7.4177e-05, -2.692e-05),
    12: (-5.2079, -7.6768e-02, 1.0687e-02, 1.6382e-04, -3.8359e-05, -4.7464e-06, -2.0658e-06, 3.1334e-07),
    13: (-4.3322, -4.5613e-02, 7.5112e-03, -9.5187e-04, 4.8345e-05, -9.7659e-07, -5.5593e-08, 1.4301e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11215794B2/embodiment-2")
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
