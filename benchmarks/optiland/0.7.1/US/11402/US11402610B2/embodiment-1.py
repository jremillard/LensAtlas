"""US11402610B2/embodiment-1: wide-angle lens, 6 elements, 3.219 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.219 / 2.05
HALF_FIELD = 45.205

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.02, None),  # 1: stop
    (4.778, 0.285, (1.5445, 55.99)),
    (10.346, 0.029, None),
    (2.27, 0.555, (1.5445, 55.99)),
    (-10.464, 0.158, None),  # 5
    (-12.769, 0.212, (1.6447, 22.48)),
    (6.081, 0.304, None),
    (-3.09, 0.374, (1.5352, 56.09)),
    (-1.949, 0.125, None),
    (-0.815, 0.289, (1.6713, 19.24)),  # 10
    (-1.151, 0.03, None),
    (1.039, 0.894, (1.5352, 56.09)),
    (1.066, 1.037, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (10.665, -1.601e-01, -1.3427e-01, 1.9501e-02, 6.9177e-01, -1.5299e+00, 1.117e+00, -1.3705e-01),
    3: (-137.49, -3.0642e-01, 2.3535e-01, -2.3145e-01, 3.2342e-03, 6.6157e-01, -1.1398e+00, 6.4568e-01),
    4: (-8.5653, -4.684e-03, 1.5513e-01, -7.413e-02, -8.8665e-02, -1.0436e-02, 4.8514e-02, 2.8277e-02),
    5: (-49.052, -5.7448e-03, -1.0798e-01, -1.8122e-01, 1.8224e-01, -1.1333e-02, -1.7667e-02, 5.944e-02),
    6: (87.824, -1.5083e-01, -1.4811e-01, -9.3699e-02, 2.1765e-01, 2.1383e-01, -1.8089e-02, -1.2954e-01),
    7: (4.9206, -5.0677e-02, -7.5145e-02, 2.2519e-02, 8.4537e-02, 1.7812e-02, -4.7755e-02, 2.5568e-02),
    8: (-4.1722, -1.1315e-01, 3.361e-02, 5.6229e-03, -4.897e-02, -2.488e-02, 8.0024e-02, -5.0058e-04),
    9: (1.5214, -1.0843e-01, 5.7746e-02, 2.5575e-02, 8.8461e-03, 1.2515e-02, 5.8725e-03, -2.8737e-03),
    10: (-6.2639, -3.8908e-03, 3.0165e-03, 9.8609e-03, -1.7808e-03, -6.1088e-03, -2.1908e-03, 1.3249e-03),
    11: (-3.5101, 4.6545e-02, -1.6086e-02, -1.7982e-03, 1.7025e-04, 1.3866e-04, 1.8139e-05, 3.6402e-06),
    12: (-7.2286, -7.151e-02, 1.1103e-02, 1.4038e-04, -4.6431e-05, -7.2001e-06, -2.2266e-06, 3.7549e-07),
    13: (-4.355, -3.8805e-02, 7.0839e-03, -9.2913e-04, 5.4988e-05, -5.9794e-07, -1.3069e-07, 7.0178e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11402610B2/embodiment-1")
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
