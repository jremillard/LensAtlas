"""US10527820B2/embodiment-1: miniature camera lens, 6 elements, 3.844 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.844 / 2.1
HALF_FIELD = 37.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (1.989, 0.23, (1.6713, 19.24)),
    (1.5106, 0.03, None),
    (1.646, 0.579, (1.5445, 55.99)),
    (-16.1912, 0.564, None),  # 5
    (-6.4254, 0.33, (1.6713, 19.24)),
    (-65257.3423, 0.417, None),
    (-2.6443, 0.397, (1.72, 46.02)),
    (-2.0439, 0.03, None),
    (3.2028, 0.645, (1.5352, 56.09)),  # 10
    (-8.4413, 0.617, None),
    (-2.2747, 0.228, (1.713, 53.87)),
    (5.4923, 0.129, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.1609, -4.6166e-02, 2.3996e-03, -1.8613e-02, -1.2347e-01, 2.5223e-01, -2.0328e-01, 6.3845e-02),
    3: (-5.4153, -1.1409e-02, 2.4382e-02, -2.4476e-01, 3.7978e-01, -3.4947e-01, 1.8602e-01, -3.992e-02),
    4: (-7.1043, 7.9037e-02, 1.1318e-02, -1.1435e-01, 1.7577e-01, -7.4785e-02, -1.8737e-02, 1.4917e-02),
    5: (115.96, -3.9064e-02, 7.4249e-03, 8.0085e-02, -2.0151e-01, 3.2313e-01, -2.479e-01, 6.606e-02),
    6: (7.5486, -1.8847e-01, -7.4907e-03, 8.2696e-02, -2.8946e-02, -1.1862e-02, 4.6254e-02, -3.5691e-02),
    7: (106.23, -1.4236e-01, 1.7053e-02, 2.1417e-02, 6.3489e-03, 3.3558e-03, -4.0117e-03, 4.5478e-04),
    8: (2.4137, 9.9328e-02, -6.202e-02, 1.1884e-02, 7.2783e-03, -1.8816e-03, -3.1843e-03, 1.9174e-03),
    9: (-5.3789, -4.759e-02, 2.0991e-02, -5.703e-03, -1.9604e-03, -5.1652e-04, 1.0744e-04, 2.2734e-04),
    10: (-3.4642, -6.6833e-02, 1.7045e-02, -5.3459e-03, -8.7527e-04, 2.2433e-04, 1.0108e-04, -1.264e-05),
    11: (16.538, -2.6684e-03, -1.1204e-02, 4.1495e-04, 2.2952e-04, 2.2475e-05, 5.2734e-06, 1.5429e-06),
    12: (-2.7464, -4.8505e-02, 7.5331e-03, 1.0398e-03, -1.143e-04, -3.933e-05, -5.6388e-06, 1.4149e-06),
    13: (-0.020815, -6.271e-02, 1.5232e-02, -1.9097e-03, 1.4465e-05, 9.9007e-06, 6.7585e-07, -1.4383e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10527820B2/embodiment-1")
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
